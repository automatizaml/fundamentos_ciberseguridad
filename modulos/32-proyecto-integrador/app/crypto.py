"""Bibliotecas estándar + AESGCM de cryptography. Sólo datos sintéticos."""
import hashlib
import hmac
import json
import os
import secrets
import stat
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")

def sha(data):
    return hashlib.sha256(data).hexdigest()

def mac(key, value):
    return hmac.new(key, canonical(value), hashlib.sha256).hexdigest()

def token_digest(token):
    return sha(token.encode("ascii"))

def password_hash(password, salt=None):
    salt = secrets.token_bytes(16) if salt is None else salt
    return salt.hex()+":"+hashlib.scrypt(password.encode(),salt=salt,n=2**15,r=8,p=1,maxmem=64*1024*1024,dklen=32).hex()

def password_ok(password, stored):
    try:
        salt, _ = stored.split(":")
        return hmac.compare_digest(password_hash(password,bytes.fromhex(salt)),stored)
    except (ValueError, TypeError):
        return False

def new_keyring():
    return {"active":"k1","data":{"k1":secrets.token_hex(32)},
            "audit":secrets.token_hex(32),"backup":secrets.token_hex(32),
            "ledger":secrets.token_hex(32),"limiter":secrets.token_hex(32)}

def validate_keyring(k):
    active=k["active"]
    if active not in k["data"] or not k["data"]: raise ValueError("clave activa ausente")
    keys=[bytes.fromhex(v) for v in [*k["data"].values(),k["audit"],k["backup"],k["ledger"],k["limiter"]]]
    if any(len(v)!=32 for v in keys) or len(set(keys))!=len(keys): raise ValueError("claves inválidas/reutilizadas")
    return k

def write_private(path, data):
    # Creación exclusiva, sin seguir symlink ni sobrescribir archivos.
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,"wb") as f:
        f.write(data); f.flush(); os.fsync(f.fileno())

def load_keyring(path):
    p=Path(path)
    if os.name=="posix" and (stat.S_IMODE(p.stat().st_mode)&0o077):
        raise PermissionError("archivo de llaves accesible por otros")
    return validate_keyring(json.loads(p.read_text()))

def aad(tenant, doc, version):
    return canonical(["lab32-document-v1",tenant,doc,version])

def encrypt(keys, tenant, doc, version, text):
    kid=keys["active"]
    nonce=secrets.token_bytes(12)
    data=AESGCM(bytes.fromhex(keys["data"][kid])).encrypt(nonce,text,aad(tenant,doc,version))
    return kid,nonce,data

def decrypt(keys, tenant, doc, version, kid, nonce, ct):
    return AESGCM(bytes.fromhex(keys["data"][kid])).decrypt(nonce,ct,aad(tenant,doc,version))

def seal(key_hex, purpose, data):
    nonce=secrets.token_bytes(12)
    return b"LAB32V1"+nonce+AESGCM(bytes.fromhex(key_hex)).encrypt(nonce,data,purpose.encode())

def unseal(key_hex, purpose, blob):
    if len(blob)<35 or blob[:7]!=b"LAB32V1": raise ValueError("formato no reconocido")
    return AESGCM(bytes.fromhex(key_hex)).decrypt(blob[7:19],blob[19:],purpose.encode())
