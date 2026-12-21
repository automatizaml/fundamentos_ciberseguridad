"""Dos conexiones SQLite y dos hilos, archivo temporal privado."""
import sqlite3,tempfile,threading
from pathlib import Path
from refresh import Rotador
def demo():
    with tempfile.TemporaryDirectory(prefix="refresh-aula-") as d:
        path=Path(d)/"db.sqlite"
        with sqlite3.connect(path) as db:
            r=Rotador(db); raw=r.inicial("u1","portal",0)
        db.close()
        barrera=threading.Barrier(2,timeout=4);resultados=[];errores=[]
        def worker():
            try:
                con=sqlite3.connect(path,timeout=4)
                try:
                    r=Rotador(con)
                    barrera.wait()
                    resultados.append(r.rotar(raw,"portal",1))
                finally:con.close()
            except Exception as exc:errores.append(type(exc).__name__)
        hs=[threading.Thread(target=worker) for _ in range(2)]
        for h in hs:h.start()
        for h in hs:h.join(10)
        if errores or any(h.is_alive() for h in hs):raise RuntimeError("prueba de concurrencia incompleta")
        con=sqlite3.connect(path)
        try:
            r=Rotador(con);nuevo=next((x for s,x in resultados if s=="ROTADO"),None)
            return {"estados":sorted(s for s,_ in resultados),
                    "familia_revocada":con.execute("SELECT revocada FROM familias").fetchone()[0]==1,
                    "sucesor":r.rotar(nuevo,"portal",2)[0],
                    "tokens":con.execute("SELECT count(*) FROM tokens").fetchone()[0]}
        finally:con.close()
if __name__=="__main__":print(demo())
