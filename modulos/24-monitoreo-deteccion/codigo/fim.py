"""FIM real de dos archivos de fixture; no escaneo ni seguimiento de enlaces."""
from pathlib import Path
import tempfile,hashlib
NAMES=("config.txt","policy.txt")
def manifest(folder):
    out={}
    for name in NAMES:
        p=folder/name
        if p.is_symlink():out[name]="SYMLINK"
        elif not p.exists():out[name]="MISSING"
        elif not p.is_file() or p.stat().st_size>4096:out[name]="UNSUPPORTED"
        else:out[name]=hashlib.sha256(p.read_bytes()).hexdigest()
    return out
def diff(before,after):return sorted(k for k in NAMES if before.get(k)!=after.get(k))
def demo():
    with tempfile.TemporaryDirectory() as d:
        p=Path(d);(p/"config.txt").write_text("allow=local\n");(p/"policy.txt").write_text("audit=on\n")
        a=manifest(p);(p/"config.txt").write_text("allow=fixture\n");(p/"policy.txt").unlink()
        b=manifest(p);return {"cambiados":diff(a,b),"policy":b["policy.txt"]}
if __name__=="__main__":print(demo())
