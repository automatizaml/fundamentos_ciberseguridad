"""Rotación y detección de reutilización en SQLite real, transacciones locales."""
import sqlite3,hashlib,secrets
def digest(raw):return hashlib.sha256(raw.encode()).hexdigest()
class Rotador:
    def __init__(self,db):
        self.db=db
        db.executescript("""CREATE TABLE IF NOT EXISTS familias(id TEXT PRIMARY KEY, sujeto TEXT, cliente TEXT, exp INTEGER, revocada INTEGER);
        CREATE TABLE IF NOT EXISTS tokens(digest TEXT PRIMARY KEY, familia TEXT REFERENCES familias(id), usado INTEGER);""")
        db.execute("PRAGMA foreign_keys=ON")
    def inicial(self,sujeto,cliente,ahora):
        familia=secrets.token_hex(16);raw=secrets.token_urlsafe(32)
        with self.db:
            self.db.execute("INSERT INTO familias VALUES(?,?,?,?,0)",(familia,sujeto,cliente,ahora+300))
            self.db.execute("INSERT INTO tokens VALUES(?,?,0)",(digest(raw),familia))
        return raw
    def rotar(self,raw,cliente,ahora):
        if not isinstance(raw,str) or len(raw)>128:return "INVALIDO",None
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            fila=self.db.execute("""SELECT t.familia,t.usado,f.cliente,f.exp,f.revocada
            FROM tokens t JOIN familias f ON f.id=t.familia WHERE digest=?""",(digest(raw),)).fetchone()
            if not fila:return "INVALIDO",None
            familia,usado,dueño,exp,rev=fila
            if dueño!=cliente or rev or ahora>=exp:return "INVALIDO",None
            if usado:
                self.db.execute("UPDATE familias SET revocada=1 WHERE id=?",(familia,))
                return "REUSO",None
            nuevo=secrets.token_urlsafe(32)
            self.db.execute("UPDATE tokens SET usado=1 WHERE digest=?",(digest(raw),))
            self.db.execute("INSERT INTO tokens VALUES(?,?,0)",(digest(nuevo),familia))
            return "ROTADO",nuevo
def demo():
    db=sqlite3.connect(":memory:");r=Rotador(db);a=r.inicial("u1","portal",0)
    mal,_=r.rotar(a,"otro",1);bien,b=r.rotar(a,"portal",1);rep,_=r.rotar(a,"portal",2);fin,_=r.rotar(b,"portal",3)
    estado={"cliente":mal,"rotar":bien,"reuso":rep,"familia":fin,"filas":db.execute("SELECT count(*) FROM tokens").fetchone()[0]};db.close();return estado
if __name__=="__main__":print(demo())
