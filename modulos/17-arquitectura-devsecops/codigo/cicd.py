"""Plan de jobs simbólico y revisión de permisos; no ejecuta workflows."""
import re
PLAN={
 "verify":{"deps":[],"confianza":"externa","permisos":["contents:read"],"acciones":[]},
 "build":{"deps":["verify"],"confianza":"revisada","permisos":["contents:read"],"acciones":[]},
 "gate":{"deps":["build"],"confianza":"revisada","permisos":["contents:read"],"acciones":[]},
}
ESQUEMA={"deps","confianza","permisos","acciones"}
def revisar(plan):
    if set(plan)!=set(PLAN):return ["jobs"]
    fallos=[]
    for job,c in plan.items():
        if set(c)!=ESQUEMA:fallos.append(job+":esquema");continue
        if c["deps"]!=PLAN[job]["deps"]:fallos.append(job+":dependencias")
        if c["confianza"]!=PLAN[job]["confianza"]:fallos.append(job+":confianza")
        if c["permisos"]!=["contents:read"]:fallos.append(job+":permisos")
        if not isinstance(c["acciones"],list) or any(type(a) is not str or not re.fullmatch(r"[a-z-]+/[a-z-]+@[0-9a-f]{40}",a) for a in c["acciones"]):fallos.append(job+":pin")
    return sorted(fallos)
def ejemplo():
    return {"base":revisar(PLAN),"variante":revisar({**PLAN,"verify":{**PLAN["verify"],"permisos":["contents:write"]}})}
if __name__=="__main__":print(ejemplo())
