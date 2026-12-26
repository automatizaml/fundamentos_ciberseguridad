"""Copia de un archivo ficticio creado por la práctica, sólo directorio temporal propio."""
from pathlib import Path
import hashlib,os,stat
def copy_fixture(root,src="source.bin",dst="evidence.bin",limit=1048576):
    if src!="source.bin" or dst!="evidence.bin" or limit<0: raise ValueError("fixed profile")
    root=Path(root)
    if not hasattr(os,"O_NOFOLLOW"): raise RuntimeError("Linux profile")
    # Se presupone root temporal creado/controlado por el invocador, sin adversario concurrente.
    with os.fdopen(os.open(root/src,os.O_RDONLY|os.O_NOFOLLOW),"rb") as f:
        before=os.fstat(f.fileno())
        if not stat.S_ISREG(before.st_mode) or before.st_size>limit: raise ValueError("regular/size")
        data=f.read(limit+1); after=os.fstat(f.fileno())
        if len(data)>limit or (before.st_size,before.st_mtime_ns,before.st_ctime_ns)!=(after.st_size,after.st_mtime_ns,after.st_ctime_ns): raise ValueError("changed")
    with (root/dst).open("xb") as f: f.write(data); f.flush(); os.fsync(f.fileno())
    observed=(root/dst).read_bytes()
    return {"bytes":len(data),"source_sha256":hashlib.sha256(data).hexdigest(),"copy_sha256":hashlib.sha256(observed).hexdigest(),"equal":data==observed}
