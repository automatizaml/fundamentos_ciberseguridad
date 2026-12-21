"""Reglas AST puntuales sobre código fuente fijo de aula; nunca ejecuta texto."""
import ast
FUENTE='def estado():\n    return {"estado": "ok"}\n'
PROHIBIDOS={"eval","exec","compile","breakpoint"}
MODULOS={"socket","subprocess","requests"}
def analizar(fuente):
    if type(fuente) is not str or len(fuente.encode("utf-8"))>4096:raise ValueError("fuente de aula")
    try:tree=ast.parse(fuente)
    except (SyntaxError,RecursionError):return [{"regla":"SINTAXIS","linea":0}]
    hallazgos=[]
    for n in ast.walk(tree):
        if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id in PROHIBIDOS:
            hallazgos.append({"regla":"LLAMADA","linea":n.lineno})
        if isinstance(n,ast.Import) and any(a.name.split(".")[0] in MODULOS for a in n.names):
            hallazgos.append({"regla":"IMPORT","linea":n.lineno})
        if isinstance(n,ast.ImportFrom) and n.module and n.module.split(".")[0] in MODULOS:
            hallazgos.append({"regla":"IMPORT","linea":n.lineno})
    return sorted(hallazgos,key=lambda x:(x["linea"],x["regla"]))
def ejemplo():return {"fuente":analizar(FUENTE),"control":analizar("breakpoint()")}
if __name__=="__main__":print(ejemplo())
