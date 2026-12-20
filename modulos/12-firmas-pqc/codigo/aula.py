"""Utilidades comunes; solo datos sintéticos y temporales privados propios."""
from contextlib import contextmanager
from tempfile import TemporaryDirectory
from pathlib import Path
import os,subprocess
from cryptography.hazmat.primitives import serialization as ser

MENSAJE=b'Acta de aula 001: aprobada'
def flip(b):
    if not b:raise ValueError('vacío')
    return bytes([b[0]^1])+b[1:]
@contextmanager
def workspace():
    with TemporaryDirectory(prefix='firmas-aula-') as d:
        yield Path(d)
def write(path,data):
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,'wb') as f:f.write(data)
def run(p,*args,ok=True):
    """CLI fija llamando solo a OpenSSL, con umask restringida en el subproceso POSIX."""
    r=subprocess.run(['openssl',*args],cwd=p,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                     timeout=20,umask=0o077)
    if ok and r.returncode:raise RuntimeError('OpenSSL no completó '+args[0])
    return r
def priv_bytes(key):
    return key.private_bytes(ser.Encoding.PEM,ser.PrivateFormat.PKCS8,ser.NoEncryption())
def cert_bytes(c):return c.public_bytes(ser.Encoding.PEM)
