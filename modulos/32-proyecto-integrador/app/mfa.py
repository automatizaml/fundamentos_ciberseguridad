"""MFA de aula con HOTP (biblioteca cryptography), TOTP RFC 6238 y códigos de un uso.
No sustituye un proveedor de identidad auditado. Sin comunicaciones externas.
"""
import base64
import hmac
import re
import secrets
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.twofactor.hotp import HOTP
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from .crypto import canonical, mac, token_digest, password_ok
from .service import deny, new_id

PERIOD=30
PENDING_SECONDS=300
RECOVERY_COUNT=8
ACTION_LIMIT=6
OTP_RE=re.compile(r"[0-9]{6}")
RECOVERY_RE=re.compile(r"[a-f0-9]{32}")

def hotp(secret,counter,digits=6,algorithm=None):
    return HOTP(secret,digits,algorithm or hashes.SHA1()).generate(counter).decode("ascii")

def totp(secret,stamp,digits=6,algorithm=None):
    return hotp(secret,int(stamp)//PERIOD,digits,algorithm)

def match(secret,code,stamp,last=-1):
    if not isinstance(code,str) or not OTP_RE.fullmatch(code): return None
    step=int(stamp)//PERIOD
    matches=[n for n in range(max(0,step-1),step+2)
             if hmac.compare_digest(hotp(secret,n),code) and n>last]
    return max(matches) if matches else None

def factor_key(keys,kid):
    # Dominio distinto al cifrado documental. Mantener kid para futura rotación.
    return hmac.digest(bytes.fromhex(keys["data"][kid]),b"LAB32/mfa-encryption/v1","sha256")

def aad(tenant,uid,enrollment):
    return canonical(["lab32/mfa/v1",tenant,uid,enrollment])

def seal_factor(keys,tenant,uid,enrollment,secret):
    kid=keys["active"];nonce=secrets.token_bytes(12)
    return kid,nonce,AESGCM(factor_key(keys,kid)).encrypt(nonce,secret,aad(tenant,uid,enrollment))

def open_factor(keys,tenant,uid,row):
    return AESGCM(factor_key(keys,row["kid"])).decrypt(bytes(row["nonce"]),bytes(row["ct"]),
            aad(tenant,uid,row["enrollment"]))

def recovery_digest(keys,tenant,uid,code):
    return mac(bytes.fromhex(keys["limiter"]),["mfa-recovery-v1",tenant,uid,code])

def active(c,tenant,uid):
    return c.one("SELECT enrollment,kid,nonce,ct,last_step FROM mfa_active WHERE tenant=? AND uid=?",(tenant,uid))

def consume(s,c,tenant,uid,factor,stamp,*,required=False,totp_only=False):
    """Bajo lock de usuario/tenant. Token emitido sólo tras commit de consumo."""
    row=active(c,tenant,uid)
    if not row:
        if required or factor is not None: deny(401,"invalid_factor")
        return "password"
    if factor is None: deny(401,"mfa_required")
    if not isinstance(factor,str): deny(401,"invalid_factor")
    if OTP_RE.fullmatch(factor):
        secret=open_factor(s.keys,tenant,uid,row)
        step=match(secret,factor,stamp,row["last_step"])
        if step is None: deny(401,"invalid_factor")
        cur=c.execute("""UPDATE mfa_active SET last_step=? WHERE tenant=? AND uid=?
                        AND enrollment=? AND last_step<?""",(step,tenant,uid,row["enrollment"],step))
        if cur.rowcount!=1: deny(401,"invalid_factor")
        return "totp"
    if not totp_only and RECOVERY_RE.fullmatch(factor):
        cur=c.execute("DELETE FROM mfa_recovery WHERE tenant=? AND uid=? AND digest=?",
                      (tenant,uid,recovery_digest(s.keys,tenant,uid,factor)))
        if cur.rowcount==1: return "recovery"
    deny(401,"invalid_factor")

def require_identity_mfa(s,c,a):
    if s.policy.require_manager_mfa_for_identity_admin and not active(c,a["tenant"],a["uid"]):
        deny(403,"mfa_enrollment_required")

class Mfa:
    def __init__(self,s): self.s=s
    def status(self,token):
        s=self.s
        with s.db.tx() as c:
            a=s.actor(c,token);t=a["tenant"];u=a["uid"]
            enabled=active(c,t,u) is not None
            n=c.one("SELECT count(*) AS n FROM mfa_recovery WHERE tenant=? AND uid=?",(t,u))["n"]
            return {"enabled":enabled,"recovery_remaining":n,"period_seconds":PERIOD,
                    "manager_policy":s.policy.require_manager_mfa_for_identity_admin}
    def guard(self,token):
        s=self.s
        # Los intentos fallidos consumen cuota en transacción separada (no rollback).
        with s.db.tx(True) as c:
            a=s.actor(c,token,True)
            bucket=mac(bytes.fromhex(s.keys["limiter"]),["mfa-action-v1",a["uid"]])
            window=s.now()//60*60
            c.execute("""INSERT INTO attempts(bucket,window_start,count) VALUES(?,?,1)
                ON CONFLICT(bucket) DO UPDATE SET count=CASE WHEN attempts.window_start=excluded.window_start
                THEN attempts.count+1 ELSE 1 END,window_start=excluded.window_start""",(bucket,window))
            count=c.one("SELECT count FROM attempts WHERE bucket=?",(bucket,))["count"]
        if count>ACTION_LIMIT: deny(429,"mfa_limited")
    def reauth(self,c,a,password):
        row=c.one("SELECT password FROM users WHERE tenant=? AND id=?",(a["tenant"],a["uid"]))
        if not row or not password_ok(password,row["password"]): deny(403,"reauth_failed")
    def start(self,token,password,factor=None):
        s=self.s;self.guard(token)
        with s.db.tx(True) as c:
            a=s.actor(c,token,True); t=a["tenant"];u=a["uid"]
            self.reauth(c,a,password)
            method=consume(s,c,t,u,factor,s.now())
            # El factor vigente sigue activo hasta confirmar el nuevo.
            secret=secrets.token_bytes(20); enrollment=new_id()
            k,n,ct=seal_factor(s.keys,t,u,enrollment,secret)
            expires=s.now()+PENDING_SECONDS
            c.execute("""INSERT INTO mfa_pending(tenant,uid,enrollment,kid,nonce,ct,session_hash,expires)
                      VALUES(?,?,?,?,?,?,?,?) ON CONFLICT(tenant,uid) DO UPDATE SET
                      enrollment=excluded.enrollment,kid=excluded.kid,nonce=excluded.nonce,ct=excluded.ct,
                      session_hash=excluded.session_hash,expires=excluded.expires""",
                      (t,u,enrollment,k,n,ct,token_digest(token),expires))
            s.audit(c,t,u,"mfa_setup_started",u)
            if method=="recovery": s.audit(c,t,u,"mfa_recovery_used",u)
            # No QR externo: Base32 de una sola entrega, para entrada manual.
            return {"enrollment":enrollment,"secret_base32":base64.b32encode(secret).decode("ascii"),
                    "expires":expires,"algorithm":"SHA1","digits":6,"period_seconds":PERIOD}
    def confirm(self,token,enrollment,code):
        s=self.s;self.guard(token)
        with s.db.tx(True) as c:
            a=s.actor(c,token,True);t=a["tenant"];u=a["uid"]
            row=c.one("SELECT * FROM mfa_pending WHERE tenant=? AND uid=?",(t,u))
            if not row or row["enrollment"]!=enrollment or row["session_hash"]!=token_digest(token) or row["expires"]<=s.now():
                deny(409,"enrollment_expired")
            step=match(open_factor(s.keys,t,u,row),code,s.now())
            if step is None: deny(401,"invalid_factor")
            c.execute("""INSERT INTO mfa_active(tenant,uid,enrollment,kid,nonce,ct,last_step) VALUES(?,?,?,?,?,?,?)
                ON CONFLICT(tenant,uid) DO UPDATE SET enrollment=excluded.enrollment,kid=excluded.kid,
                nonce=excluded.nonce,ct=excluded.ct,last_step=excluded.last_step""",
                (t,u,enrollment,row["kid"],bytes(row["nonce"]),bytes(row["ct"]),step))
            c.execute("DELETE FROM mfa_pending WHERE tenant=? AND uid=?",(t,u))
            codes=self.issue(c,t,u)
            n=self.revoke_all(c,t,u)
            s.audit(c,t,u,"mfa_activated",u)
            return {"enabled":True,"recovery_codes":codes,"revoked_sessions":n}
    def issue(self,c,t,u):
        c.execute("DELETE FROM mfa_recovery WHERE tenant=? AND uid=?",(t,u))
        codes=[secrets.token_hex(16) for _ in range(RECOVERY_COUNT)]
        for code in codes:
            c.execute("INSERT INTO mfa_recovery(tenant,uid,digest) VALUES(?,?,?)",
                      (t,u,recovery_digest(self.s.keys,t,u,code)))
        return codes
    def revoke_all(self,c,t,u):
        return c.execute("UPDATE sessions SET revoked=1 WHERE tenant=? AND uid=? AND revoked=0",(t,u)).rowcount
    def rotate(self,token,password,factor):
        s=self.s;self.guard(token)
        with s.db.tx(True) as c:
            a=s.actor(c,token,True);t=a["tenant"];u=a["uid"]
            self.reauth(c,a,password)
            consume(s,c,t,u,factor,s.now(),required=True,totp_only=True)
            codes=self.issue(c,t,u)
            # Elimina una eventual sustitución pendiente; las sesiones se cierran.
            c.execute("DELETE FROM mfa_pending WHERE tenant=? AND uid=?",(t,u))
            n=self.revoke_all(c,t,u)
            s.audit(c,t,u,"mfa_recovery_rotated",u)
            return {"enabled":True,"recovery_codes":codes,"revoked_sessions":n}
