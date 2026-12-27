"""Almacén histórico LAB32: manifiesto anclado, segmentos sellados y consulta acotada.

Solo fixtures sintéticos. No conecta red, no modifica la tabla caliente, no
promueve datos a un SIEM activo. Clave de archivo distinta de la clave audit.
"""
from __future__ import annotations
import hashlib
import hmac
import json
import os
import re
import secrets
import stat
import zlib
from pathlib import Path
from types import SimpleNamespace

from .crypto import canonical,sha,seal,unseal
from .log_reader import private_dir
from .siem import EVENT_COLUMNS,EVENT_LIMIT,event_material,proof
from .siem_model import CATALOG

TENANTS=("lab-a","lab-b")
SCOPES=("hot_snapshot","synthetic_storage")
MAX_ROWS=500_000 # por tenant/archivo; dos archivos del perfil million
CHUNK_ROWS=1000
MAX_RAW=1024*1024
MAX_BLOB=MAX_RAW+1024
MAX_MANIFEST=256*1024
MAX_TIME=4_102_444_800
EVENT_KEYS=set(EVENT_COLUMNS)|{"tenant","mode","tag"}
DESC_KEYS={"index","first","last","rows","min_received","max_received","raw_bytes","bytes","sha256"}

class ArchiveError(ValueError):pass

def require(test,code):
    if not test:raise ArchiveError(code)

def integer(x,lo,hi):return type(x) is int and lo<=x<=hi
def hexstr(x,n):return isinstance(x,str) and re.fullmatch(r"[0-9a-f]{"+str(n)+"}",x) is not None
def ident(x):return isinstance(x,str) and re.fullmatch(r"[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}",x) is not None

def validate_keys(audit,archive):
    require(hexstr(audit,64) and hexstr(archive,64) and audit!=archive,"KEY_SCOPE")

def row_check(s,t,row):
    require(isinstance(row,dict) and set(row)==EVENT_KEYS and row["tenant"]==t and row["mode"]=="synthetic","ROW_SCOPE")
    require(ident(row["asset"]) and ident(row["generation"]),"ROW_ID")
    require(integer(row["event_no"],1,2**53-1) and integer(row["batch_seq"],1,2_000_000_000)
            and integer(row["offset_no"],1,16) and integer(row["count"],1,100),"ROW_NUMBERS")
    require(all(integer(row[k],0,MAX_TIME) for k in ("observed","received","processed"))
            and row["processed"]>=row["received"],"ROW_CLOCK")
    code=row["code"];require(isinstance(code,str) and code in CATALOG and code!="collector_gap","ROW_CODE")
    require((row["source"],row["category"],row["severity"])==CATALOG[code] and (code!="collector_checkpoint" or row["count"]==1),"ROW_CATALOG")
    require(hexstr(row["tag"],64) and hmac.compare_digest(row["tag"],proof(s,t,"event",event_material(row))),"ROW_MAC")
    return row

def filename(i):return f"chunk-{i:06d}.enc"
def purpose(t,a,which):return f"lab32/tier/v1/{t}/{a}/{which}"

def write_at(dfd,name,data):
    fd=os.open(name,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_CLOEXEC,0o600,dir_fd=dfd)
    with os.fdopen(fd,"wb") as f:
        f.write(data);f.flush();os.fsync(f.fileno())

def read_at(dfd,name,limit):
    fd=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC,dir_fd=dfd)
    with os.fdopen(fd,"rb") as f:
        st=os.fstat(f.fileno())
        require(stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and not st.st_mode&0o077 and st.st_nlink==1,"PRIVATE_FILE")
        require(st.st_size<=limit,"FILE_BOUND")
        b=f.read(limit+1)
        require(len(b)<=limit,"FILE_BOUND")
        return b

def strict_json(data):
    def pairs(seq):
        d={}
        for k,v in seq:
            require(k not in d,"JSON_DUPLICATE");d[k]=v
        return d
    obj=json.loads(data,object_pairs_hook=pairs)
    require(canonical(obj)==data,"JSON_CANONICAL")
    return obj

def unpack(raw,expected):
    require(integer(expected,1,MAX_RAW),"RAW_BOUND")
    d=zlib.decompressobj()
    result=d.decompress(raw,expected+1)
    require(len(result)==expected and d.eof and not d.unconsumed_tail and not d.unused_data,"COMPRESSED_BOUND")
    return result

def descriptor(i,rows,raw,blob):
    return {"index":i,"first":rows[0]["event_no"],"last":rows[-1]["event_no"],
            "rows":len(rows),"min_received":min(r["received"] for r in rows),
            "max_received":max(r["received"] for r in rows),"raw_bytes":len(raw),
            "bytes":len(blob),"sha256":sha(blob)}

def build(path,tenant,scope,rows,audit_key,archive_key,expected_rows,source_cursor):
    """Publica manifiesto al final; un directorio incompleto jamás es un archivo válido.

    fsync de cada fichero y del directorio. La evidencia anterior no se elimina.
    El ancla devuelta se debe guardar por separado, en custodia de confianza.
    """
    validate_keys(audit_key,archive_key)
    require(tenant in TENANTS and scope in SCOPES and integer(expected_rows,1,MAX_ROWS)
            and integer(source_cursor,1,2**53-1),"BUILD_CONTRACT")
    require(scope!="hot_snapshot" or expected_rows<=EVENT_LIMIT,"HOT_BOUND")
    path=Path(path);path.mkdir(mode=0o700,exist_ok=False)
    archive_id=secrets.token_hex(16);s=SimpleNamespace(keys={"audit":audit_key})
    desc=[];buf=[];previous=0;total=0
    with private_dir(path) as fd:
        def flush():
            i=len(desc)+1
            raw=canonical(buf);require(len(raw)<=MAX_RAW,"RAW_BOUND")
            blob=seal(archive_key,purpose(tenant,archive_id,filename(i)),zlib.compress(raw,6))
            require(len(blob)<=MAX_BLOB,"BLOB_BOUND")
            write_at(fd,filename(i),blob);desc.append(descriptor(i,buf,raw,blob));buf.clear()
        for row in rows:
            # Copy so a mutable producer cannot modify previously verified rows.
            checked=row_check(s,tenant,dict(row))
            require(previous<checked["event_no"]<=source_cursor and total<expected_rows,"ROW_ORDER")
            previous=checked["event_no"];total+=1;buf.append(checked)
            if len(buf)==CHUNK_ROWS:flush()
        require(total==expected_rows,"ROW_COUNT")
        if buf:flush()
        os.fsync(fd)
        data={"version":1,"tenant":tenant,"scope":scope,"archive_id":archive_id,
              "rows":total,"source_cursor":source_cursor,"chunks":desc}
        plain=canonical(data);require(len(plain)<MAX_MANIFEST-64,"MANIFEST_BOUND")
        blob=seal(archive_key,purpose(tenant,archive_id,"manifest"),plain)
        write_at(fd,"manifest.enc",blob);os.fsync(fd)
    return {"version":1,"tenant":tenant,"scope":scope,"archive_id":archive_id,"manifest_sha256":sha(blob)}

def validate_manifest(data,anchor):
    require(isinstance(data,dict) and set(data)=={"version","tenant","scope","archive_id","rows","source_cursor","chunks"},"MANIFEST_FIELDS")
    require(all(data[k]==anchor[k] for k in ("version","tenant","scope","archive_id")),"MANIFEST_SCOPE")
    require(integer(data["rows"],1,MAX_ROWS) and integer(data["source_cursor"],1,2**53-1)
            and isinstance(data["chunks"],list) and 1<=len(data["chunks"])<=(MAX_ROWS+CHUNK_ROWS-1)//CHUNK_ROWS,"MANIFEST_BOUND")
    require(data["scope"]!="hot_snapshot" or data["rows"]<=EVENT_LIMIT,"HOT_BOUND")
    prev=0;count=0
    for i,d in enumerate(data["chunks"],1):
        require(isinstance(d,dict) and set(d)==DESC_KEYS and d["index"]==i
                and integer(d["first"],prev+1,data["source_cursor"]) and integer(d["last"],d["first"],data["source_cursor"])
                and integer(d["rows"],1,CHUNK_ROWS) and d["last"]-d["first"]+1>=d["rows"]
                and integer(d["min_received"],0,MAX_TIME) and integer(d["max_received"],d["min_received"],MAX_TIME)
                and integer(d["raw_bytes"],1,MAX_RAW) and integer(d["bytes"],35,MAX_BLOB)
                and hexstr(d["sha256"],64),"SEGMENT_DESCRIPTOR")
        prev=d["last"];count+=d["rows"]
    require(count==data["rows"],"MANIFEST_COUNT")
    return data

class Archive:
    def __init__(self,path,anchor,tenant,audit_key,archive_key):
        validate_keys(audit_key,archive_key)
        require(isinstance(anchor,dict) and set(anchor)=={"version","tenant","scope","archive_id","manifest_sha256"}
                and type(anchor["version"]) is int and anchor["version"]==1 and tenant in TENANTS
                and anchor["tenant"]==tenant and anchor["scope"] in SCOPES
                and hexstr(anchor["archive_id"],32) and hexstr(anchor["manifest_sha256"],64),"ANCHOR_SCOPE")
        self.path=Path(path);self.anchor=anchor.copy();self.tenant=tenant;self.key=archive_key
        self.s=SimpleNamespace(keys={"audit":audit_key})
    def manifest(self,fd):
        blob=read_at(fd,"manifest.enc",MAX_MANIFEST)
        require(hmac.compare_digest(sha(blob),self.anchor["manifest_sha256"]),"ANCHOR_DIGEST")
        plain=unseal(self.key,purpose(self.tenant,self.anchor["archive_id"],"manifest"),blob)
        return validate_manifest(strict_json(plain),self.anchor)
    def chunk(self,fd,d):
        name=filename(d["index"]);blob=read_at(fd,name,MAX_BLOB)
        require(len(blob)==d["bytes"] and hmac.compare_digest(sha(blob),d["sha256"]),"SEGMENT_DIGEST")
        raw=unpack(unseal(self.key,purpose(self.tenant,self.anchor["archive_id"],name),blob),d["raw_bytes"])
        rows=strict_json(raw);require(isinstance(rows,list) and len(rows)==d["rows"],"SEGMENT_COUNT")
        prev=0
        for r in rows:
            row_check(self.s,self.tenant,r)
            require(r["event_no"]>prev,"SEGMENT_ORDER");prev=r["event_no"]
        require(descriptor(d["index"],rows,raw,blob)==d,"SEGMENT_METADATA")
        return rows
    def verify(self):
        """Scrub completo. A diferencia de search, verifica TODOS los segmentos."""
        with private_dir(self.path) as fd:
            m=self.manifest(fd);n=0;raw=0;size=0
            expected={"manifest.enc",*(filename(d["index"]) for d in m["chunks"])}
            require(set(os.listdir(fd))==expected,"DIRECTORY_INVENTORY")
            for d in m["chunks"]:
                n+=len(self.chunk(fd,d));raw+=d["raw_bytes"];size+=d["bytes"]
            require(n==m["rows"],"VERIFICATION_COUNT")
            return {"verified_rows":n,"segments":len(m["chunks"]),"raw_segment_bytes":raw,
                    "encrypted_segment_bytes":size,"manifest_bytes":os.stat("manifest.enc",dir_fd=fd,follow_symlinks=False).st_size}
    def search(self,first,last,limit=50):
        """Rango de cursor, máximo 16 segmentos candidatos, sin consulta arbitraria.
        El resultado prueba los segmentos leídos, NO certifica los demás.
        """
        require(integer(first,1,2**53-1) and integer(last,first,2**53-1) and integer(limit,1,50),"SEARCH_BOUND")
        with private_dir(self.path) as fd:
            m=self.manifest(fd);candidates=[d for d in m["chunks"] if d["last"]>=first and d["first"]<=last]
            require(len(candidates)<=16,"SEARCH_RANGE_TOO_WIDE")
            result=[];scanned=0;next_first=None
            for d in candidates:
                scanned+=1
                for row in self.chunk(fd,d):
                    if first<=row["event_no"]<=last:
                        if len(result)==limit:
                            next_first=row["event_no"];break
                        result.append(row)
                if next_first is not None:break
            return {"events":result,"segments_read":scanned,"next_first":next_first,"scope":m["scope"]}
    def cold_copy(self,dest):
        """Copia exacta de ciphertext a destino nuevo; nunca mueve ni elimina origen."""
        self.verify()
        dest=Path(dest);dest.mkdir(mode=0o700,exist_ok=False)
        with private_dir(self.path) as src,private_dir(dest) as dst:
            m=self.manifest(src)
            for d in m["chunks"]:
                name=filename(d["index"]);b=read_at(src,name,MAX_BLOB)
                require(sha(b)==d["sha256"],"COPY_DIGEST")
                write_at(dst,name,b)
            os.fsync(dst)
            manifest=read_at(src,"manifest.enc",MAX_MANIFEST)
            require(sha(manifest)==self.anchor["manifest_sha256"],"COPY_ANCHOR")
            write_at(dst,"manifest.enc",manifest);os.fsync(dst)
        return Archive(dest,self.anchor,self.tenant,self.s.keys["audit"],self.key).verify()

def snapshot_hot(service,tenant,dest,archive_key):
    """Snapshot de lectura consistente. PostgreSQL: REPEATABLE READ READ ONLY.
    Rechaza modo local_vm, fuente vacía o fuera de cuotas. No poda ni restaura.
    """
    require(tenant in TENANTS,"TENANT")
    with service.db.tx() as c:
        if c.pg:c.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ READ ONLY")
        service.ready(c);c.tenant(tenant)
        require(c.one("SELECT id FROM tenants WHERE id=?",(tenant,)) is not None,"TENANT")
        s=c.one("SELECT event_cursor FROM siem_stats WHERE tenant=?",(tenant,))
        n=c.one("SELECT count(*) n FROM siem_events WHERE tenant=?",(tenant,))["n"]
        require(s is not None and integer(n,1,EVENT_LIMIT),"HOT_BOUND")
        rows=(dict(r) for r in c.all("SELECT * FROM siem_events WHERE tenant=? ORDER BY event_no LIMIT ?",(tenant,EVENT_LIMIT+1)))
        return build(dest,tenant,"hot_snapshot",rows,service.keys["audit"],archive_key,n,s["event_cursor"])
