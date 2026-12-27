"""Manifiesto de código y comprobación de paquetes de aula, NO SBOM formal ni provenance."""
import importlib.metadata as md
import json
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.exceptions import InvalidSignature
from .crypto import canonical,sha
ROOT=Path(__file__).resolve().parents[1]
ALLOWED={".py",".sql",".yaml",".yml",".conf",".txt",".json",".js",".css",".html",".cjs",".sh"}
TOP=("Dockerfile","compose.yaml","compose.postgres.yaml","compose.staging.yaml","compose.policy.yaml","requirements-app.txt","requirements-test.txt","requirements-postgres.txt","requirements-tooling.txt",".dockerignore")

def manifest(root=ROOT):
    root=Path(root).resolve();paths=[]
    for name in TOP:
        p=root/name
        if p.is_file():paths.append(p)
    for name in ("app","infra","tests","fixtures","scripts"):
        if (root/name).is_symlink():raise ValueError("unexpected symlink")
        for p in (root/name).rglob("*"):
            if p.is_symlink(): raise ValueError("unexpected symlink")
            if p.is_file() and p.suffix in ALLOWED and "__pycache__" not in p.parts:
                paths.append(p)
    rows=[]
    for p in sorted(set(paths)):
        if p.is_symlink() or not p.resolve().is_relative_to(root):raise ValueError("unexpected symlink")
        data=p.read_bytes()
        rows.append({"path":p.relative_to(root).as_posix(),"bytes":len(data),"sha256":sha(data)})
    return {"format":"LAB32-source-v1","files":rows}

def compare(expected,root=ROOT):
    return expected==manifest(root)

def sign_demo(value):
    private=Ed25519PrivateKey.generate()
    return private.public_key(),private.sign(canonical(value))
def verify(value,key,sig):
    try:key.verify(sig,canonical(value));return True
    except InvalidSignature:return False

def packages(root=ROOT):
    observations=[]
    for f in ("requirements-app.txt","requirements-test.txt"):
        for line in (Path(root)/f).read_text().splitlines():
            line=line.strip()
            if not line or line.startswith(("#","-r")): continue
            name,expected=line.split("==",1)
            try: installed=md.version(name)
            except md.PackageNotFoundError:installed=None
            observations.append({"name":name,"expected":expected,"observed":installed,"match":installed==expected})
    return observations

if __name__=="__main__":
    m=manifest();p,s=sign_demo(m)
    print(json.dumps({"files":len(m["files"]),"manifest_digest":sha(canonical(m)),
                      "ephemeral_signature_verified":verify(m,p,s),"packages":packages()},indent=2))
