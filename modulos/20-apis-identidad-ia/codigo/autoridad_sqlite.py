"""Política y mutación atómicas en SQLite memoria, no RLS."""
import sqlite3
def db_aula():
    c=sqlite3.connect(":memory:")
    c.executescript("""
    CREATE TABLE actores(id TEXT PRIMARY KEY, tenant TEXT NOT NULL, activo INT NOT NULL, version INT NOT NULL, rol TEXT NOT NULL);
    CREATE TABLE docs(tenant TEXT NOT NULL, id INTEGER NOT NULL, dueño TEXT NOT NULL, estado TEXT NOT NULL, version INTEGER NOT NULL, titulo TEXT NOT NULL, PRIMARY KEY(tenant,id));
    INSERT INTO actores VALUES('u1','A',1,1,'editor'),('u2','B',1,1,'lector');
    INSERT INTO docs VALUES('A',1,'u1','borrador',1,'A-v1'),('B',1,'u2','borrador',1,'B-v1'),('A',2,'u1','firmado',1,'A-final');
    """)
    return c
def editar(c,actor,tenant,doc,version_token,version_doc,scope,titulo):
    if scope!="doc:edit" or not isinstance(titulo,str) or not 1<=len(titulo)<=80:return False
    with c:
        q=c.execute("""UPDATE docs SET titulo=?, version=version+1
        WHERE tenant=? AND id=? AND version=? AND estado='borrador' AND dueño=?
        AND EXISTS (SELECT 1 FROM actores WHERE id=? AND tenant=docs.tenant AND activo=1 AND version=? AND rol='editor')""",
        (titulo,tenant,doc,version_doc,actor,actor,version_token))
        return q.rowcount==1
def demo():
    c=db_aula()
    try:
        otro=editar(c,"u1","B",1,1,1,"doc:edit","no")
        firmado=editar(c,"u1","A",2,1,1,"doc:edit","no")
        permitido=editar(c,"u1","A",1,1,1,"doc:edit","A-v2")
        version=editar(c,"u1","A",1,1,1,"doc:edit","no")
        with c:c.execute("UPDATE actores SET activo=0,version=2 WHERE id='u1'")
        baja=editar(c,"u1","A",1,1,2,"doc:edit","no")
        docs=[list(x) for x in c.execute("SELECT tenant,id,version,titulo FROM docs ORDER BY tenant,id")]
        return {"otro":otro,"firmado":firmado,"permitido":permitido,"version_antigua":version,"baja":baja,"docs":docs}
    finally:c.close()
if __name__=="__main__":print(demo())
