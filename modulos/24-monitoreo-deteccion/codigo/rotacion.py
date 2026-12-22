"""Rotación real de archivos propios por rename; lectura del descriptor anterior."""
from pathlib import Path
import tempfile
def demo():
    with tempfile.TemporaryDirectory() as x:
        p=Path(x)/"app.log";old=p.with_suffix(".old");p.write_text("evt-1\n")
        with p.open() as f:
            first=f.readline().strip();ino=p.stat().st_ino
            p.rename(old);p.write_text("evt-3\n")
            with old.open("a") as w:w.write("evt-2\n")
            return {"primero":first,"viejo":f.readline().strip(),"nuevo":p.read_text().strip(),
                    "inode_viejo":old.stat().st_ino==ino,"inode_nuevo":p.stat().st_ino!=ino}
if __name__=="__main__":print(demo())
