"""Operaciones reales sólo sobre archivo temporal propio; no privilegios."""
import tempfile,os,stat
from pathlib import Path
def bits(m):return f"{stat.S_IMODE(m):04o}"
def demo():
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/"fixture.txt";p.write_text("aula\n");p.chmod(0o640)
        a=p.stat()
        p.chmod(0o600);b=p.stat()
        return {"antes":bits(a.st_mode),"despues":bits(b.st_mode),"propio":b.st_uid==os.geteuid(),"bytes":b.st_size}
if __name__=="__main__":print(demo())
