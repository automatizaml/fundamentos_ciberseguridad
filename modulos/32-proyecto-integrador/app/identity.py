"""Administración mínima de identidades del tenant; no es un IdP ni un panel global."""
from dataclasses import asdict
import re
import secrets
from .crypto import password_hash, token_digest
from .service import deny, new_id
from .mfa import require_identity_mfa

ROLES=("reader","editor")

def require_manager(a):
    if a["role"]!="manager": deny(403,"forbidden")

def bounded_role(role):
    if role not in ROLES: deny(422,"invalid_request")

class Identity:
    def __init__(self,service): self.s=service

    def users(self,token):
        s=self.s
        with s.db.tx() as c:
            a=s.actor(c,token)
            rows=c.all("""SELECT u.id,u.login,u.role,u.enabled,u.revision,
               (SELECT count(*) FROM sessions q WHERE q.tenant=u.tenant AND q.uid=u.id
                    AND q.revoked=0 AND q.expires>?) AS active_sessions
               FROM users u WHERE u.tenant=? AND (?='manager' OR u.id=?) ORDER BY u.login LIMIT 60""",
               (s.now(),a["tenant"],a["role"],a["uid"]))
            return {"tenant":a["tenant"],"users":[dict(x) for x in rows]}

    def settings(self,token):
        s=self.s
        with s.db.tx() as c:
            a=s.actor(c,token)
            count=c.one("""SELECT count(*) AS n FROM sessions
               WHERE tenant=? AND uid=? AND revoked=0 AND expires>?""",(a["tenant"],a["uid"],s.now()))["n"]
            return {"policy":asdict(s.policy),"current_expires":a["expires"],"active_sessions":count,"schema_version":3}

    def create(self,token,alias,role):
        s=self.s; bounded_role(role)
        if not re.fullmatch(r"[a-z][a-z0-9-]{2,19}",alias): deny(422,"invalid_request")
        with s.db.tx(True) as c:
            a=s.actor(c,token,True); require_manager(a); require_identity_mfa(s,c,a)
            tenant=a["tenant"]
            login=tenant+"-user-"+alias
            if c.one("SELECT id FROM users WHERE tenant=? AND login=?",(tenant,login)):
                deny(409,"login_exists")
            if c.one("SELECT count(*) AS n FROM users WHERE tenant=?",(tenant,))["n"]>=s.policy.tenant_user_limit:
                deny(409,"user_limit")
            # Evitar trabajo costoso antes de comprobar permisos, duplicado y cupo.
            password=secrets.token_urlsafe(24)
            digest=password_hash(password)
            uid=new_id()
            c.execute("INSERT INTO users(id,tenant,login,password,role,enabled) VALUES(?,?,?,?,?,1)",
                      (uid,tenant,login,digest,role))
            s.audit(c,tenant,a["uid"],"user_created",uid)
            # Única entrega de credencial aleatoria de fixture; no lectura posterior.
            return {"id":uid,"login":login,"role":role,"enabled":1,"revision":1,"initial_password":password}

    def target(self,c,token,uid):
        """Advisory locks de actor y destino ANTES del lock de tenant.
        El login y las escrituras de cada usuario toman su mismo lock primero.
        """
        s=self.s
        first=s.actor(c,token); require_manager(first)
        row=c.one("SELECT id,role FROM users WHERE tenant=? AND id=?",(first["tenant"],uid))
        if not row: deny(404,"not_found")
        if row["role"]=="manager" or row["id"]==first["uid"]: deny(403,"protected_account")
        for ident in sorted({first["uid"],uid}): c.lock_user(ident)
        a=s.actor(c,token,True); require_manager(a); require_identity_mfa(s,c,a)
        row=c.one("SELECT id,role,enabled,revision FROM users WHERE tenant=? AND id=?",(a["tenant"],uid))
        if not row: deny(404,"not_found")
        if row["role"]=="manager" or row["id"]==a["uid"]: deny(403,"protected_account")
        return a,row

    def update(self,token,uid,revision,role,enabled):
        s=self.s; bounded_role(role)
        with s.db.tx(True) as c:
            a,row=self.target(c,token,uid)
            if row["revision"]!=revision: deny(409,"stale_identity")
            if row["role"]==role and bool(row["enabled"])==enabled:
                return {"revision":revision,"changed":False,"revoked_sessions":0}
            cur=c.execute("""UPDATE users SET role=?,enabled=?,revision=revision+1
                         WHERE tenant=? AND id=? AND revision=? AND role IN ('reader','editor')""",
                         (role,int(enabled),a["tenant"],uid,revision))
            if cur.rowcount!=1: deny(409,"stale_identity")
            n=self.revoke(c,a["tenant"],uid)
            if row["role"]!=role: s.audit(c,a["tenant"],a["uid"],"user_role_changed",uid)
            if bool(row["enabled"])!=enabled:
                s.audit(c,a["tenant"],a["uid"],"user_enabled" if enabled else "user_disabled",uid)
            s.audit(c,a["tenant"],a["uid"],"user_sessions_revoked",uid)
            return {"revision":revision+1,"changed":True,"revoked_sessions":n}

    def revoke(self,c,tenant,uid,except_hash=None):
        sql="UPDATE sessions SET revoked=1 WHERE tenant=? AND uid=? AND revoked=0 AND expires>?"
        args=(tenant,uid,self.s.now())
        if except_hash is not None: sql+=" AND token_hash<>?"; args+= (except_hash,)
        return c.execute(sql,args).rowcount

    def revoke_target(self,token,uid):
        s=self.s
        with s.db.tx(True) as c:
            a,_=self.target(c,token,uid)
            n=self.revoke(c,a["tenant"],uid)
            s.audit(c,a["tenant"],a["uid"],"user_sessions_revoked",uid)
            return {"revoked_sessions":n}

    def revoke_others(self,token):
        s=self.s
        with s.db.tx(True) as c:
            a=s.actor(c,token,True)
            n=self.revoke(c,a["tenant"],a["uid"],token_digest(token))
            s.audit(c,a["tenant"],a["uid"],"other_sessions_revoked","session")
            return {"revoked_sessions":n}

