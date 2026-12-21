"""Ejecuta contratos reales sobre Portal propio y genera resumen offline."""
from app import Portal
from contratos import Contrato,Resultado,evaluar
from cobertura import medir
from evidencia import manifiesto
REVISION="lab-v2"
FIXTURE_ID="F-PORTAL-1"
AMBITO="portal-documental-lab"
CASOS=[
 ("C-01","CLARA","D-1","leer",None,False,404,0,1,{"error"}),
 ("C-02","DANI","D-2","leer",None,False,200,0,1,{"id","titulo","estado","version"}),
 ("C-03","ANA","D-2","leer",None,False,404,0,1,{"error"}),
 ("C-04","ANA","D-1","enviar",1,False,200,1,1,{"id","estado","version"}),
 ("C-05","BETO","D-1","aprobar",1,False,409,0,1,{"error"}),
 ("C-06","BETO","D-1","aprobar",2,True,503,0,0,{"error"}),
 ("C-07","BETO","D-1","aprobar",2,False,200,1,1,{"id","estado","version"}),
 ("C-08","CLARA","D-1","leer",None,False,200,0,1,{"id","titulo","estado","version"}),
 ("C-09","ELI","D-1","archivar",3,False,404,0,1,{"error"}),
 ("C-10","BETO","D-1","archivar",3,False,200,1,1,{"id","estado","version"}),
 ("C-11","CLARA","D-1","leer",None,False,404,0,1,{"error"}),
 ("C-12","DANI","D-1","leer",None,False,200,0,1,{"id","titulo","estado","version"}),
]
# Oráculos de contenido y cambio, declarados separadamente del código de la app.
RESPUESTAS={
 "C-01":{"error":"no disponible"},"C-03":{"error":"no disponible"},
 "C-05":{"error":"conflicto"},"C-06":{"error":"temporal"},
 "C-09":{"error":"no disponible"},"C-11":{"error":"no disponible"},
 "C-02":{"id":"D-2","titulo":"Informe B2","estado":"borrador","version":1},
 "C-04":{"id":"D-1","estado":"revision","version":2},
 "C-07":{"id":"D-1","estado":"aprobado","version":3},
 "C-08":{"id":"D-1","titulo":"Informe A","estado":"aprobado","version":3},
 "C-10":{"id":"D-1","estado":"archivado","version":4},
 "C-12":{"id":"D-1","titulo":"Informe B","estado":"aprobado","version":1},
}
CAMBIOS={
 "C-04":("A","D-1","ANA","Informe A","revision",2),
 "C-07":("A","D-1","ANA","Informe A","aprobado",3),
 "C-10":("A","D-1","ANA","Informe A","archivado",4),
}
EVENTOS={
 "C-01":("A","CLARA","denegado",0),"C-02":("B","DANI","permitido",1),
 "C-03":("A","ANA","denegado",0),"C-04":("A","ANA","permitido",2),
 "C-05":("A","BETO","conflicto",2),"C-07":("A","BETO","permitido",3),
 "C-08":("A","CLARA","permitido",3),"C-09":("A","ELI","denegado",0),
 "C-10":("A","BETO","permitido",4),"C-11":("A","CLARA","denegado",0),
 "C-12":("B","DANI","permitido",1),
}
def ejecutar():
    import json
    p=Portal();filas=[]
    try:
        for id,actor,doc,accion,v,fallo,estado,cambios,eventos,campos in CASOS:
            previo=p.estado();n=len(p.eventos())
            status,response=p.operar(actor,doc,accion,v,fallo)
            despues=p.estado()
            # La app no crea ni elimina filas: diferencia de filas en posición fija.
            delta=sum(a!=b for a,b in zip(previo,despues,strict=True))
            r=Resultado(status,delta,len(p.eventos())-n,frozenset(response))
            c=Contrato(id,estado,cambios,eventos,frozenset(campos))
            e=evaluar(c,r)
            esperado=tuple(CAMBIOS[id] if id in CAMBIOS and x[:2]==CAMBIOS[id][:2] else x for x in previo)
            if response!=RESPUESTAS[id]:e["fallos"].append("contenido")
            if despues!=esperado:e["fallos"].append("estado exacto")
            if id in EVENTOS and r.eventos==1:
                t,a,res,ver=EVENTOS[id]
                ev=json.loads(p.eventos()[-1][0])
                if (ev["tenant"],ev["actor"],ev["resultado"],ev["version"],ev["accion"])!=(t,a,res,ver,accion):
                    e["fallos"].append("contenido evento")
            if e["fallos"]:e["veredicto"]="FALLA"
            filas.append({"caso":id,"revision":REVISION,"contrato":id,
                          "observacion":{"estado":status,"cambios":delta,"eventos":r.eventos,"campos":sorted(r.campos),"fallos":e["fallos"]},
                          "resultado":e["veredicto"]})
        return {"revision":REVISION,"fixture":FIXTURE_ID,"alcance":AMBITO,"resumen":medir([c[0] for c in CASOS],{f["caso"]:f["resultado"] for f in filas}),
                "casos":filas,"manifiesto":manifiesto(filas)}
    finally:p.cerrar()
if __name__=="__main__":
    import json
    print(json.dumps(ejecutar(),ensure_ascii=False,indent=2))
