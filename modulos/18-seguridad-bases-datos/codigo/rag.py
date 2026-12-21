"""Recuperación léxica de aula: filtro de ámbito antes del ranking. No embeddings."""
from identidad import autorizado,resolver
from modelo import preparar
def recuperar(c,actor,consulta,k):
    if not autorizado(actor,"leer",getattr(actor,"tenant",None)):raise PermissionError("actor")
    if type(k) is not int or not 1<=k<=5 or not isinstance(consulta,str) or not 1<=len(consulta)<=80:raise ValueError("consulta")
    tokens=set(consulta.lower().split())
    filas=c.execute("SELECT documento_id,id,texto FROM fragmento WHERE tenant=?",(actor.tenant,)).fetchall()
    hits=[(doc,i,len(tokens & set(texto.split()))) for doc,i,texto in filas]
    return sorted((x for x in hits if x[2]),key=lambda x:(-x[2],x[0],x[1]))[:k]
def ejemplo():
    c=preparar()
    try:return {"A":recuperar(c,resolver("ana","A"),"seguridad presupuesto",3),"B":recuperar(c,resolver("bea","B"),"seguridad presupuesto",3)}
    finally:c.close()
if __name__=="__main__":print(ejemplo())
