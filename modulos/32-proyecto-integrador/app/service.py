"""Lógica de negocio del laboratorio. Sin llamadas a servicios externos."""
import hmac
import re
import secrets
import time
import uuid
from .config import Policy
from .crypto import sha,mac,token_digest,password_hash,password_ok,encrypt,decrypt,validate_keyring

class Rechazo(Exception):
    def __init__(self,status,code):
        self.status,self.code=status,code

def deny(status,code):
    raise Rechazo(status,code)

def new_id():
    return str(uuid.uuid4())

def seed(db):
    """Sólo tenants/usuarios ficticios; claves aleatorias de uso local, se devuelven una vez."""
    records=[]
    for tenant in ("lab-a","lab-b"):
        for role in ("reader","editor","manager"):
            records.append({"uid":new_id(),"tenant":tenant,"login":f"{tenant}-{role}","role":role,"password":secrets.token_urlsafe(24)})
    with db.tx(True) as c:
        for tenant in ("lab-a","lab-b"): c.execute("INSERT INTO tenants(id) VALUES(?)",(tenant,))
        for x in records:
            c.execute("INSERT INTO users(id,tenant,login,password,role,enabled) VALUES(?,?,?,?,?,1)",
                      (x["uid"],x["tenant"],x["login"],password_hash(x["password"]),x["role"]))
    return records

class Service:
    def __init__(self,db,keys,clock=None,policy=None):
        self.db,self.keys=db,validate_keyring(keys)
        self.clock=clock or time.time
        self.policy=policy or Policy()
        self.dummy=password_hash(secrets.token_urlsafe(24))
    def now(self): return int(self.clock())
    def ready(self,c):
        if c.one("SELECT status FROM system_state WHERE id=1")["status"]!="LAB_READY":
            deny(503,"restore_pending")
    def login(self,login,password,factor=None):
        now=self.now(); window=now//60*60
        # Sólo identidades registradas tienen bucket propio. Cuentas inexistentes
        # comparten un bucket; el alta está acotada por tenant.
        with self.db.tx(True) as c:
            self.ready(c)
            known=c.one("SELECT id FROM users WHERE login=?",(login,))
            bucket=mac(bytes.fromhex(self.keys["limiter"]),["login",login if known else "unknown"])
            c.execute("""INSERT INTO attempts(bucket,window_start,count) VALUES(?,?,1)
                ON CONFLICT(bucket) DO UPDATE SET count=CASE WHEN attempts.window_start=excluded.window_start
                THEN attempts.count+1 ELSE 1 END,window_start=excluded.window_start""",(bucket,window))
            count=c.one("SELECT count FROM attempts WHERE bucket=?",(bucket,))["count"]
        if count>self.policy.login_attempts: deny(429,"login_limited")
        with self.db.tx(True) as c:
            self.ready(c)
            row=c.one("SELECT id,tenant,password,role,enabled FROM users WHERE login=?",(login,))
            ok=password_ok(password,row["password"] if row else self.dummy)
            if not row or not ok or not row["enabled"]: deny(401,"invalid_credentials")
            c.lock_user(row["id"])
            row=c.one("SELECT id,tenant,password,role,enabled FROM users WHERE id=?",(row["id"],))
            if not row or not row["enabled"] or not password_ok(password,row["password"]): deny(401,"invalid_credentials")
            c.tenant(row["tenant"],True)
            # Serialise creation per principal; remove expired/revoked and enforce a bound.
            c.execute("DELETE FROM sessions WHERE uid=? AND (expires<=? OR revoked=1)",(row["id"],now))
            if c.one("SELECT count(*) AS n FROM sessions WHERE uid=?",(row["id"],))["n"]>=self.policy.session_limit: deny(429,"session_limit")
            from .mfa import consume
            method=consume(self,c,row["tenant"],row["id"],factor,self.now())
            token=secrets.token_urlsafe(32)
            c.execute("INSERT INTO sessions(token_hash,tenant,uid,expires) VALUES(?,?,?,?)",
                      (token_digest(token),row["tenant"],row["id"],now+self.policy.session_seconds))
            if method!="password": self.audit(c,row["tenant"],row["id"],"mfa_login_"+method,"session")
            self.audit(c,row["tenant"],row["id"],"login_ok","session")
            return {"access_token":token,"token_type":"bearer","expires_in":self.policy.session_seconds}
    def actor(self,c,token,write=False):
        self.ready(c)
        if not re.fullmatch(r"[A-Za-z0-9_-]{43}",token): deny(401,"invalid_session")
        d=token_digest(token)
        sql="""SELECT s.tenant,s.uid,s.expires,s.revoked,u.role,u.enabled
            FROM sessions s JOIN users u ON s.uid=u.id AND s.tenant=u.tenant WHERE s.token_hash=?"""
        row=c.one(sql,(d,))
        if not row or row["revoked"] or row["expires"]<=self.now() or not row["enabled"]: deny(401,"invalid_session")
        if write:
            # Consistent lock order: user, then tenant. Recheck after lock.
            c.lock_user(row["uid"])
            row=c.one(sql,(d,))
            if not row or row["revoked"] or row["expires"]<=self.now() or not row["enabled"]: deny(401,"invalid_session")
        c.tenant(row["tenant"],write)
        return row
    def audit(self,c,tenant,actor,event,obj):
        old=c.one("SELECT seq,hash FROM audit WHERE tenant=? ORDER BY seq DESC LIMIT 1",(tenant,))
        seq=old["seq"]+1 if old else 1; prev=old["hash"] if old else "0"*64
        stamp=self.now()
        material=[tenant,seq,stamp,actor,event,obj,prev]
        digest=mac(bytes.fromhex(self.keys["audit"]),material)
        c.execute("INSERT INTO audit VALUES(?,?,?,?,?,?,?,?)",(tenant,seq,stamp,actor,event,obj,prev,digest))
    def logout(self,token):
        with self.db.tx(True) as c:
            a=self.actor(c,token,True)
            c.execute("UPDATE sessions SET revoked=1 WHERE token_hash=?",(token_digest(token),))
            self.audit(c,a["tenant"],a["uid"],"logout","session")
    def me(self,token):
        with self.db.tx() as c:
            a=self.actor(c,token)
            return {"tenant":a["tenant"],"uid":a["uid"],"role":a["role"]}
    @staticmethod
    def can_write(a):
        if a["role"] not in ("editor","manager"): deny(403,"forbidden")
    @staticmethod
    def can_read(a,row):
        # manager: ámbito del tenant; editor/reader: operaciones o sus propios documentos HR.
        return a["role"]=="manager" or row["purpose"]=="operations" or row["owner"]==a["uid"]
    def doc(self,c,a,doc):
        row=c.one("SELECT tenant,id,owner,purpose,version,deleted FROM docs WHERE tenant=? AND id=?",
                  (a["tenant"],doc))
        if not row or row["deleted"] or not self.can_read(a,row): deny(404,"not_found")
        return row
    def require_owner(self,a,row):
        self.can_write(a)
        if a["role"]!="manager" and a["uid"]!=row["owner"]: deny(403,"forbidden")
    def version(self,c,a,doc,version):
        r=c.one("SELECT kid,nonce,ct,digest FROM versions WHERE tenant=? AND doc=? AND version=?",
                (a["tenant"],doc,version))
        if not r: deny(409,"version_missing")
        plain=decrypt(self.keys,a["tenant"],doc,version,r["kid"],bytes(r["nonce"]),bytes(r["ct"]))
        if not hmac.compare_digest(sha(plain),r["digest"]): deny(500,"integrity_error")
        return plain.decode("utf-8"),r["digest"]
    def put_version(self,c,a,doc,version,text):
        data=text.encode("utf-8")
        if len(data)>65536 or not data: deny(422,"invalid_size")
        kid,nonce,ct=encrypt(self.keys,a["tenant"],doc,version,data); digest=sha(data)
        c.execute("INSERT INTO versions VALUES(?,?,?,?,?,?,?)",(a["tenant"],doc,version,kid,nonce,ct,digest))
        return digest
    def create(self,token,purpose,text):
        with self.db.tx(True) as c:
            a=self.actor(c,token,True); self.can_write(a)
            doc=new_id()
            c.execute("INSERT INTO docs(tenant,id,owner,purpose,version) VALUES(?,?,?,?,1)",(a["tenant"],doc,a["uid"],purpose))
            digest=self.put_version(c,a,doc,1,text)
            self.audit(c,a["tenant"],a["uid"],"document_created",doc)
            return {"id":doc,"version":1,"digest":digest}
    def read(self,token,doc):
        with self.db.tx(True) as c:
            a=self.actor(c,token,True); row=self.doc(c,a,doc)
            text,digest=self.version(c,a,doc,row["version"])
            self.audit(c,a["tenant"],a["uid"],"document_read",doc)
            return {"id":doc,"version":row["version"],"purpose":row["purpose"],"text":text,"digest":digest}
    def listing(self,token,purpose):
        with self.db.tx(True) as c:
            a=self.actor(c,token,True)
            rows=c.all("""SELECT id,owner,purpose,version FROM docs WHERE tenant=? AND deleted=0 AND purpose=?
                AND (?='manager' OR purpose='operations' OR owner=?) ORDER BY id LIMIT 100""",
                (a["tenant"],purpose,a["role"],a["uid"]))
            self.audit(c,a["tenant"],a["uid"],"document_list","collection")
            return [{"id":r["id"],"version":r["version"],"purpose":r["purpose"]} for r in rows]
    def update(self,token,doc,expected,text):
        with self.db.tx(True) as c:
            a=self.actor(c,token,True); row=self.doc(c,a,doc); self.require_owner(a,row)
            cur=c.execute("UPDATE docs SET version=version+1 WHERE tenant=? AND id=? AND version=? AND deleted=0",
                          (a["tenant"],doc,expected))
            if cur.rowcount!=1: deny(409,"stale_version")
            digest=self.put_version(c,a,doc,expected+1,text)
            self.audit(c,a["tenant"],a["uid"],"document_updated",doc)
            return {"id":doc,"version":expected+1,"digest":digest}
    def suppress(self,token,doc):
        with self.db.tx(True) as c:
            a=self.actor(c,token,True); row=self.doc(c,a,doc)
            if a["role"]!="manager": deny(403,"forbidden")
            # Logical restriction only; not a legal deletion or physical erasure.
            c.execute("UPDATE docs SET deleted=1 WHERE tenant=? AND id=?",(a["tenant"],doc))
            c.execute("INSERT INTO suppressions VALUES(?,?,?)",(a["tenant"],doc,self.now()))
            self.audit(c,a["tenant"],a["uid"],"document_suppressed",doc)
    def intent(self,token,doc,version,digest,idem,confirm):
        if confirm is not True: deny(422,"explicit_confirmation_required")
        with self.db.tx(True) as c:
            a=self.actor(c,token,True); row=self.doc(c,a,doc)
            old=c.one("SELECT id,doc,version,digest FROM intents WHERE tenant=? AND actor=? AND idem=?",
                      (a["tenant"],a["uid"],idem))
            if old:
                if (old["doc"],old["version"],old["digest"])!=(doc,version,digest): deny(409,"idempotency_conflict")
                return {"intent_id":old["id"],"replayed":True}
            if row["version"]!=version: deny(409,"stale_version")
            _,actual=self.version(c,a,doc,version)
            if not hmac.compare_digest(actual,digest): deny(409,"digest_mismatch")
            i=new_id()
            c.execute("INSERT INTO intents VALUES(?,?,?,?,?,?,?,?)",(a["tenant"],i,a["uid"],doc,version,digest,self.now(),idem))
            self.audit(c,a["tenant"],a["uid"],"intent_recorded",doc)
            return {"intent_id":i,"replayed":False}
    def retrieve(self,token,purpose,query):
        # ACL before decrypt/scoring. No LLM or external embeddings.
        with self.db.tx(True) as c:
            a=self.actor(c,token,True)
            rows=c.all("""SELECT id,version FROM docs WHERE tenant=? AND purpose=? AND deleted=0
                          AND (?='manager' OR purpose='operations' OR owner=?) ORDER BY id LIMIT 100""",
                        (a["tenant"],purpose,a["role"],a["uid"]))
            words=set(query.casefold().split()); hits=[]
            for r in rows:
                text,_=self.version(c,a,r["id"],r["version"])
                score=len(words & set(text.casefold().split()))
                if score: hits.append({"id":r["id"],"version":r["version"],"score":score})
            self.audit(c,a["tenant"],a["uid"],"retrieval","collection")
            return sorted(hits,key=lambda x:(-x["score"],x["id"]))[:5]
