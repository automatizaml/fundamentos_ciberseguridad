"""Proyección explícita de eventos sin copiar claims, tokens ni argumentos."""
ACCIONES={"leer","editar","sesion","rag","delegar","revocar"}
RESULTADOS={"PERMITIDO","DENEGADO","EXPIRADO","REUSO"}
def evento(accion,resultado,actor,tenant,correlacion,version):
    if accion not in ACCIONES or resultado not in RESULTADOS or actor not in {"u1","u2","s1","anon"} or tenant not in {"A","B","ninguno"} or type(correlacion) is not int or type(version) is not int:return None
    return {"accion":accion,"resultado":resultado,"actor":actor,"tenant":tenant,"correlacion":correlacion,"politica":version}
def demo():
    return {"evento":evento("rag","DENEGADO","u1","A",7,1),"campo_no_confiable":evento("arbitraria","DENEGADO","u1","A",8,1)}
if __name__=="__main__":print(demo())
