"""Apertura descriptor-relative, nombres cerrados, O_NOFOLLOW; sólo fixture."""
import os, tempfile, stat
from pathlib import Path
def leer(base,nombre):
    if nombre not in {"dato.txt","alias.txt","sub"}:return None
    dfd=os.open(base,os.O_RDONLY|os.O_DIRECTORY)
    try:
        try:fd=os.open(nombre,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=dfd)
        except OSError:return None
        try:
            if not stat.S_ISREG(os.fstat(fd).st_mode):return None
            data=os.read(fd,65)
            return data.decode("utf-8") if len(data)<=64 else None
        finally:os.close(fd)
    finally:os.close(dfd)
def demo():
    with tempfile.TemporaryDirectory() as d:
        p=Path(d);(p/"dato.txt").write_text("fixture")
        (p/"alias.txt").symlink_to("dato.txt");(p/"sub").mkdir()
        return {"regular":leer(p,"dato.txt"),"symlink":leer(p,"alias.txt"),
                "directorio":leer(p,"sub"),"fuera":leer(p,"../dato.txt")}
if __name__=="__main__":print(demo())
