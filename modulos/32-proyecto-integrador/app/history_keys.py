"""Ciclo de vida opt-in de la clave de archivo. Sólo laboratorio; broker software opcional, sin borrado.
El ancla SQL es un compromiso con el conjunto ordenado de claves (no almacena claves).
Cada generación es un archivo de creación exclusiva. Una transición incompleta queda HOLD.
"""
from dataclasses import dataclass,field
import hmac
import os
import re
import secrets
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from .archive_tiers import require,hexstr,integer,read_at,write_at,strict_json
from .crypto import canonical,sha,seal,unseal
from .log_reader import private_dir
from .history_kms import RemoteSchedule, CONFIG

MAX_GENERATIONS=16
NAME=re.compile(r"history\.keys\.([0-9]{2})\.json")
MAGIC=b"LAB32V2"

@dataclass(frozen=True)
class Schedule:
    # Never expose key material via repr, API or logs. Generation zero is legacy.
    values:tuple[str,...]=field(repr=False)
    def __post_init__(self):
        require(2<=len(self.values)<=MAX_GENERATIONS+1 and all(hexstr(v,64) for v in self.values)
                and len(set(self.values))==len(self.values),"HISTORY_KEY_SCHEDULE")
    @property
    def generation(self):return len(self.values)-1
    @property
    def anchor(self):return commitment(self.values)

def commitment(values):
    return sha(canonical(["lab32/history/key-schedule/v1",[sha(bytes.fromhex(v)) for v in values]]))
def material(key):
    require(not isinstance(key,RemoteSchedule),"HISTORY_REMOTE_NO_EXPORT")
    return key.values if isinstance(key,Schedule) else (key,)
def metadata(key):
    return {"generation":key.generation,"anchor":key.anchor} if isinstance(key,(Schedule,RemoteSchedule)) else None
def validate(audit,key,other=()):
    if isinstance(key,RemoteSchedule):
        forbidden=(audit,*other)
        require(all(hexstr(k,64) for k in forbidden) and not ({sha(bytes.fromhex(k)) for k in forbidden}&set(key.fingerprints))
                and key.live(),"HISTORY_REMOTE_SCOPE")
        return
    vals=material(key)
    require(hexstr(audit,64) and all(hexstr(k,64) for k in vals)
            and not set(vals)&{audit,*other},"HISTORY_KEY_SCOPE")

def read_key(root):
    with private_dir(root) as fd:
        require(CONFIG not in os.listdir(fd),"HISTORY_REMOTE_NO_LOCAL")
        legacy=read_at(fd,"history.key",64).decode("ascii")
        require(hexstr(legacy,64),"HISTORY_KEY")
        names=[n for n in os.listdir(fd) if n.startswith("history.keys.")]
        require(len(names)<=MAX_GENERATIONS and all(NAME.fullmatch(n) for n in names),"HISTORY_KEY_FILES")
        vals=[legacy]
        for i,name in enumerate(sorted(names),1):
            require(name==f"history.keys.{i:02d}.json","HISTORY_KEY_SEQUENCE")
            r=strict_json(read_at(fd,name,1024))
            require(isinstance(r,dict) and set(r)=={"generation","previous","key"}
                    and type(r["generation"]) is int and r["generation"]==i
                    and hmac.compare_digest(str(r["previous"]),commitment(vals))
                    and hexstr(r["key"],64) and r["key"] not in vals,"HISTORY_KEY_RECORD")
            vals.append(r["key"])
        return Schedule(tuple(vals)) if names else legacy

def read_runtime_key(root):
    """Modo explícito; nunca caer a llaves locales si falla el proveedor."""
    with private_dir(root) as fd:
        names=os.listdir(fd)
        if CONFIG in names:
            require(not any(n=="history.key" or n.startswith("history.keys.") for n in names),"HISTORY_KMS_MIXED")
            record=strict_json(read_at(fd,CONFIG,4096))
            remote=True
        else:remote=False;record=None
    return RemoteSchedule.from_config(record) if remote else read_key(root)

def append_key(root,current,forbidden=()):
    """Operator only: append, fsync. No overwrite, no deletion. DB CAS follows separately."""
    vals=material(current);generation=len(vals)
    require(generation<=MAX_GENERATIONS,"HISTORY_KEY_CAP")
    require(read_key(root)==current,"HISTORY_KEY_STALE")
    key=secrets.token_hex(32)
    require(key not in (*vals,*forbidden),"HISTORY_KEY_REUSE")
    with private_dir(root) as fd:
        write_at(fd,f"history.keys.{generation:02d}.json",canonical(
            {"generation":generation,"previous":commitment(vals),"key":key}))
        os.fsync(fd)
    return read_key(root)

def db_state(c):
    if c.pg:found=c.one("SELECT to_regclass('lab32.history_crypto') IS NOT NULL AS present")["present"]
    else:found=c.one("SELECT 1 AS n FROM sqlite_master WHERE type='table' AND name='history_crypto'") is not None
    if not found:return None
    rows=c.all("SELECT id,generation,anchor FROM history_crypto")
    require(len(rows)==1 and rows[0]["id"]==1 and integer(rows[0]["generation"],1,MAX_GENERATIONS)
            and hexstr(rows[0]["anchor"],64),"HISTORY_CRYPTO_STATE")
    return {"generation":rows[0]["generation"],"anchor":rows[0]["anchor"]}

def matches(c,key):
    return db_state(c)==metadata(key) and key is not None and (not isinstance(key,RemoteSchedule) or key.live())
def enforce(c,key):require(matches(c,key),"HISTORY_KEY_BINDING")

def advance_sqlite(db,root,audit,other=(),expected=0,resume=False):
    """Must be offline after strict scrub/backup. Recover only the immediately staged file.
    SQL transition cannot delete or demote a generation; stale running workers fail at commit.
    """
    from .history_schema import present
    require(db.path is not None and integer(expected,0,MAX_GENERATIONS-1),"HISTORY_KEY_EXPECTED")
    with db.tx(True) as c:
        require(present(c) and c.one("SELECT status FROM system_state WHERE id=1")["status"]=="LAB_READY","HISTORY_KEY_SCHEMA")
        state=db_state(c)
        require((state["generation"] if state else 0)==expected,"HISTORY_KEY_REVISION")
        current=read_key(root);validate(audit,current,other)
        if resume:
            require(isinstance(current,Schedule) and current.generation==expected+1,"HISTORY_KEY_RESUME")
            vals=current.values[:-1];previous=Schedule(vals) if expected else vals[0]
            require(state==metadata(previous),"HISTORY_KEY_RESUME_ANCHOR")
            new=current
        else:
            enforce(c,current)
            new=append_key(root,current,(audit,*other))
        validate(audit,new,other)
        if state:
            require(c.execute("UPDATE history_crypto SET generation=?,anchor=? WHERE id=1 AND generation=? AND anchor=?",
                              (new.generation,new.anchor,expected,state["anchor"])).rowcount==1,"HISTORY_KEY_CAS")
        else:
            c.execute("CREATE TABLE history_crypto(id INTEGER PRIMARY KEY CHECK(id=1),generation INTEGER NOT NULL CHECK(generation BETWEEN 1 AND 16),anchor TEXT NOT NULL)")
            c.execute("INSERT INTO history_crypto VALUES(1,?,?)",(new.generation,new.anchor))
        enforce(c,new)
    return new

def encrypt_history(key,purpose,data):
    if isinstance(key,RemoteSchedule):return key.encrypt(purpose,data)
    if not isinstance(key,Schedule):return seal(key,purpose,data)
    gen=key.generation.to_bytes(4,"big");nonce=secrets.token_bytes(12)
    aad=canonical(["lab32/history/seal/v2",purpose,gen.hex()])
    return MAGIC+gen+nonce+AESGCM(bytes.fromhex(key.values[key.generation])).encrypt(nonce,data,aad)
def generation(blob):
    require(isinstance(blob,bytes) and len(blob)>=35,"HISTORY_BLOB_HEADER")
    if blob[:7]==b"LAB32V1":return 0
    require(blob[:7]==MAGIC and len(blob)>=39,"HISTORY_BLOB_HEADER")
    gen=int.from_bytes(blob[7:11],"big")
    require(integer(gen,1,MAX_GENERATIONS),"HISTORY_BLOB_GENERATION")
    return gen
def decrypt_history(key,purpose,blob):
    if isinstance(key,RemoteSchedule):return key.decrypt(purpose,blob)
    gen=generation(blob);vals=material(key)
    require(gen<len(vals),"HISTORY_KEY_MISSING")
    if gen==0:return unseal(vals[0],purpose,blob)
    return AESGCM(bytes.fromhex(vals[gen])).decrypt(blob[11:23],blob[23:],canonical(
        ["lab32/history/seal/v2",purpose,blob[7:11].hex()]))
