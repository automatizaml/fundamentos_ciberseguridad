"""Flujo extremo a extremo offline: snapshot, hallazgo, fix, retest."""
from datetime import timedelta
from alcance import ejemplo, Solicitud, Accion, T0
from configuracion import Regla, revisar
from matriz import Caso, Estado, Resultado, resumir
from evidencia import sintetizar, manifiesto, verificar
from flujo import Hallazgo, confirmar, declarar, retest
from reporte import Fila, exportar
from prioridad import Contexto, priorizar


def ejecutar():
    a = ejemplo()
    s = Solicitud("evaluador-a", "portal-lab", Accion.EXAMINAR, T0 + timedelta(minutes=10))
    if not a.decidir(s)[0]:
        raise PermissionError("preflight")
    reglas = [Regla("T1","cache_reservada",False), Regla("T2","registro",True)]
    casos = [Caso(r.id, control, "portal-lab", 1)
             for r, control in zip(reglas, ("C-CACHE-01", "C-LOG-01"))]
    antes = revisar(reglas, {"cache_reservada":True, "registro":True})
    despues = revisar(reglas, {"cache_reservada":False, "registro":True})
    objetos = {}
    resultados = {}
    for build, vista in (("B1", antes), ("B2", despues)):
        resultados[build] = []
        for caso, estado in vista.items():
            eid = f"E-{build}-{caso}"
            objetos[eid] = sintetizar({"caso":caso,"build":build,"estado":estado.value})
            resultados[build].append(Resultado(caso,estado,build,eid))
    esperado = manifiesto(objetos)
    if not verificar(objetos, esperado):
        raise ValueError("integridad del paquete")
    h = confirmar(Hallazgo("H1","B1"),"E-B1-T1")
    h = declarar(h,"B2","dev-a")
    h = retest(h,build="B2",evaluador="eval-b",evidencia="E-B2-T1",
               mismo_control=True,base_pasa=despues["T2"]==Estado.PASA,
               denegacion_pasa=despues["T1"]==Estado.PASA)
    prioridad, _ = priorizar(Contexto(True,False,"interna",3,False),T0.date())
    js,csv_texto = exportar([Fila("H1","T1","B1",antes["T1"],"E-B1-T1",prioridad)])
    return {"antes": resumir(casos,resultados["B1"],"B1"),
            "despues": resumir(casos,resultados["B2"],"B2"),
            "cierre": h.fase.value,"objetos":len(esperado),"informe_json":js,"informe_csv":csv_texto}


if __name__ == "__main__":
    print(ejecutar())
