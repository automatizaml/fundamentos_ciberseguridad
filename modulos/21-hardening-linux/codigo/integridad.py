"""SHA256 sobre archivos temporales de fixture, detecta modificación."""
import hashlib,tempfile
from pathlib import Path
def hash_p(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def demo():
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"config";p.write_bytes(b"version=1\n");a=hash_p(p);p.write_bytes(b"version=2\n");b=hash_p(p)
        return {"digests_64":len(a)==len(b)==64,"cambio_detectado":a!=b,"reproducible":b==hash_p(p)}
if __name__=="__main__":print(demo())
