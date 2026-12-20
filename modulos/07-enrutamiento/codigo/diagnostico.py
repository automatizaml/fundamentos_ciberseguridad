"""Evaluación de evidencias sintéticas, no scanner y no lectura de máquinas."""
def analizar(e):
    """Booleanos o None = desconocido. No implica causalidad."""
    campos=("dns","ruta","tcp","tls","http")
    if set(e)!=set(campos) or any(v is not None and type(v) is not bool for v in e.values()):
        raise ValueError("esquema")
    for i,f in enumerate(campos):
        if e[f] is False:
            if any(e[g] is True for g in campos[i+1:]):
                return {"estado":"inconsistente","fase":f,"siguiente":"revisar contexto/tiempo y endpoint de evidencias"}
            return {"estado":"fallo_observado","fase":f,
                    "siguiente":{"dns":"resolutor y nombre","ruta":"tabla, namespace y retorno",
                                 "tcp":"listener y política en ambos extremos","tls":"nombre/cadena/negociación",
                                 "http":"respuesta, proxy y dependencia"}[f]}
        if e[f] is None:
            return {"estado":"evidencia_incompleta","fase":f,"siguiente":"observar fase faltante en el contexto correcto"}
    return {"estado":"fases_observadas","fase":None,"siguiente":"validar contrato y autorización del recurso"}


if __name__=="__main__":
    for e in (dict(dns=True,ruta=True,tcp=False,tls=None,http=None),
              dict(dns=True,ruta=True,tcp=True,tls=True,http=False),
              dict(dns=True,ruta=None,tcp=None,tls=None,http=None)):
        print(analizar(e))
