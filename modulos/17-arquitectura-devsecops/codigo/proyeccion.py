"""DTO público de un documento de aula: seleccionar, no excluir por listas negras."""
REGISTRO={"id":"D-1","estado":"aprobado","titulo":"Informe A",
          "cuerpo":"texto ficticio no público","referencia_clave":"REF-LAB"}
PUBLICOS=("id","estado")
VISTA=("id","estado","titulo")
def proyectar(registro,perfil):
    campos={"publico":PUBLICOS,"vista":VISTA}.get(perfil)
    if campos is None:return None
    if any(k not in registro or type(registro[k]) is not str for k in campos):raise ValueError("contrato DTO")
    return {k:registro[k] for k in campos}
def ejemplo():return {"publico":proyectar(REGISTRO,"publico"),"vista":proyectar(REGISTRO,"vista"),
                       "desconocido":proyectar(REGISTRO,"otro")}
if __name__=="__main__":print(ejemplo())
