"""Firma y evidencia en una transacción; compare-and-swap por versión."""
from modelo import preparar
from identidad import autorizado,resolver
def firmar(c,actor,id,version,fallo=False):
    if not autorizado(actor,"firmar",getattr(actor,"tenant",None)):return "DENEGADO"
    if type(id) is not int or type(version) is not int or min(id,version)<1:raise ValueError("id/versión")
    c.execute("BEGIN")
    try:
        cur=c.execute("UPDATE documento SET estado='firmado',version=version+1 WHERE tenant=? AND id=? AND version=? AND estado='borrador'",
                      (actor.tenant,id,version))
        if cur.rowcount!=1:
            c.rollback();return "NO_APLICADO"
        if fallo:raise RuntimeError("fallo de aula")
        c.execute("INSERT INTO evento VALUES(?,?,?,'firma')",(actor.tenant,id,version+1))
        c.commit();return "PASA"
    except Exception:
        c.rollback();raise
def estado(c,tenant,id):
    return c.execute("SELECT estado,version FROM documento WHERE tenant=? AND id=?",(tenant,id)).fetchone()
def ejemplo():
    c=preparar()
    try:
        a=resolver("ana","A")
        try:firmar(c,a,1,1,True)
        except RuntimeError:pass
        antes=estado(c,"A",1)
        ok=firmar(c,a,1,1)
        return {"rollback":antes,"firma":ok,"repetir":firmar(c,a,1,1),"B":estado(c,"B",1),"eventos":c.execute("SELECT count(*) FROM evento").fetchone()[0]}
    finally:c.close()
if __name__=="__main__":print(ejemplo())
