"""Reconciliar amenazas, requisitos y pruebas de control declaradas."""
from stride import AMENAZAS
MAPA={f"R{i:02}":f"P{i:02}" for i in range(1,11)}
ESTADOS={"PASA","FALLA","NO_EJECUTADO","BLOQUEADO"}
def medir(amenazas,mapa,observaciones):
    requeridos={a.requisito for a in amenazas}
    if set(mapa)-requeridos:raise ValueError("requisito no previsto")
    esperados=set(mapa.values())
    if set(observaciones)-esperados or set(observaciones.values())-ESTADOS:raise ValueError("observación fuera de plan")
    filas=[]
    for r in sorted(requeridos):
        p=mapa.get(r)
        filas.append((r,p,observaciones.get(p,"NO_EJECUTADO") if p else "SIN_PRUEBA"))
    return {"requisitos":len(filas),"con_prueba":sum(bool(f[1]) for f in filas),
            "pasa":sum(f[2]=="PASA" for f in filas),"filas":filas}
def ejemplo():
    r=medir(AMENAZAS,MAPA,{"P01":"PASA","P02":"FALLA","P03":"BLOQUEADO"})
    return {k:v for k,v in r.items() if k!="filas"}
if __name__=="__main__":print(ejemplo())
