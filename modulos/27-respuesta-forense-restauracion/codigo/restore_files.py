"""TAR sin compresión íntegro de bytes propios, sin extracción a filesystem."""
import io,tarfile
from huella import manifest,verify
ALLOWED={"config.json","document.txt"}
def pack(files):
    if not set(files)<=ALLOWED: raise ValueError("profile")
    with io.BytesIO() as buf:
        with tarfile.open(fileobj=buf,mode="w") as t:
            for name,data in sorted(files.items()):
                if len(data)>4096: raise ValueError("size")
                i=tarfile.TarInfo(name);i.size=len(data);i.mtime=0;i.mode=0o600
                t.addfile(i,io.BytesIO(data))
        return buf.getvalue()
def unpack(blob):
    if len(blob)>32768: raise ValueError("archive size")
    result={}
    with tarfile.open(fileobj=io.BytesIO(blob),mode="r:") as t:
        for m in t:
            if m.name not in ALLOWED or m.name in result or not m.isfile() or m.size>4096 or m.size<0: raise ValueError("member")
            f=t.extractfile(m)
            if f is None: raise ValueError("member")
            data=f.read(m.size+1)
            if len(data)!=m.size: raise ValueError("truncated")
            result[m.name]=data
    return result
