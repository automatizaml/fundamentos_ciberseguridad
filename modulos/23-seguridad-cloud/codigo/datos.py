"""Clasificación y residencia por policy ficticia, no dictamen legal."""
POL={"publico":{"cl-aula","region-b-aula"},"reservado":{"cl-aula"},"sensible":{"cl-aula"}}
def check(kind,paths):
    if not paths or kind not in POL:return False
    return all(x in POL[kind] for x in paths)
def demo():return {"permitido":check("sensible",["cl-aula","cl-aula"]),"backup_fuera":check("sensible",["cl-aula","region-b-aula"]),"sin_conocer":check("reservado",[])}
if __name__=="__main__":print(demo())
