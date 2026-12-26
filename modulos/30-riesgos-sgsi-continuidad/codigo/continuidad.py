"""BIA y recuperación sobre fixtures; no toca servicios reales."""
import hashlib
import sqlite3
from cuantitativo import number, positive, integer
from gobierno import coverage

def bia_curve(hours,segments):
    """Costo incremental por hora en intervalos [anterior, fin]; último tramo debe cubrir horas."""
    number(hours)
    elapsed=0.; loss=0.
    for end,rate in segments:
        number(end); number(rate)
        if end<=elapsed: raise ValueError("segmentos no crecientes")
        loss+=max(0,min(end,hours)-elapsed)*rate
        elapsed=end
    if hours>elapsed: raise ValueError("horizonte sin cubrir")
    return loss

def objectives(failure,point,ready,capacity,rto,rpo,mbco,proof):
    for value in (failure,rto,rpo,mbco): number(value)
    values={"rto":None,"rpo":None,"capacity":None}
    if ready is not None:
        number(ready,failure); values["rto"]=ready-failure
    if point is not None:
        number(point,0,failure); values["rpo"]=failure-point
    if capacity is not None:
        values["capacity"]=number(capacity)
    if proof not in ("PASS","FAIL","PARTIAL","UNKNOWN"): raise ValueError("prueba")
    fail=(values["rto"] is not None and values["rto"]>rto or
          values["rpo"] is not None and values["rpo"]>rpo or
          capacity is not None and capacity<mbco or proof=="FAIL")
    state="FAIL" if fail else "UNKNOWN" if None in values.values() or proof!="PASS" else "PASS"
    return values|{"state":state}

def critical_path(nodes):
    if not nodes: raise ValueError("grafo vacío")
    for name,info in nodes.items():
        number(info["hours"])
        if len(set(info["deps"]))!=len(info["deps"]) or any(d not in nodes for d in info["deps"]):
            raise ValueError("dependencia duplicada o ausente")
    remaining=set(nodes); order=[]; end={}; paths={}
    while remaining:
        ready=sorted(n for n in remaining if all(d in end for d in nodes[n]["deps"]))
        if not ready: raise ValueError("ciclo")
        for n in ready:
            deps=nodes[n]["deps"]
            last=max(deps,key=lambda x:(end[x],x)) if deps else None
            end[n]=nodes[n]["hours"]+(end[last] if last else 0)
            paths[n]=(paths[last] if last else [])+[n]
            order.append(n); remaining.remove(n)
    last=max(end,key=lambda n:(end[n],n))
    return {"order":order,"finish":end,"hours":end[last],"path":paths[last],
            "serial_hours":sum(n["hours"] for n in nodes.values())}

def backlog(arrival,capacity,downtime):
    number(arrival); number(capacity); number(downtime)
    b=arrival*downtime
    return {"pending":b,"clear_hours":0 if b==0 else b/(capacity-arrival) if capacity>arrival else None}

def capacity_needed(backlog_units,arrival,hours):
    number(backlog_units); number(arrival); positive(hours)
    return arrival+backlog_units/hours

def interval_queue(start,intervals):
    b=number(start); out=[]
    for arrived,served_capacity in intervals:
        number(arrived); number(served_capacity)
        processed=min(b+arrived,served_capacity)
        b+=arrived-processed
        out.append({"processed":processed,"pending":b})
    return out

def strategies(options,rto,rpo,required_independence):
    number(rto); number(rpo)
    result=[]
    for opt in options:
        number(opt["cost"])
        number(opt["rto"]); number(opt["rpo"])
        if opt["rto"]<=rto and opt["rpo"]<=rpo and (not required_independence or opt["independent"]):
            result.append(opt)
    return sorted(result,key=lambda o:o["cost"])

def digest(blob): return hashlib.sha256(blob).hexdigest()
def check_objects(con,objects):
    missing=[]; mismatched=[]
    for key,expected in con.execute("SELECT object_id,digest FROM manifest ORDER BY object_id"):
        if key not in objects: missing.append(key)
        elif digest(objects[key])!=expected: mismatched.append(key)
    integrity=con.execute("PRAGMA integrity_check").fetchone()[0]
    return {"integrity":integrity,"missing":missing,"mismatched":mismatched,
            "state":"PASS" if integrity=="ok" and not missing and not mismatched else "FAIL"}

def restore_demo():
    objects={"A":b"documento sintetico A","B":b"documento sintetico B"}
    src=sqlite3.connect(":memory:"); dst=sqlite3.connect(":memory:")
    try:
        src.execute("CREATE TABLE manifest(object_id TEXT PRIMARY KEY,digest TEXT NOT NULL)")
        src.executemany("INSERT INTO manifest VALUES (?,?)",[(k,digest(v)) for k,v in objects.items()])
        src.commit(); src.backup(dst)
        src.execute("INSERT INTO manifest VALUES (?,?)",("C",digest(b"C"))); src.commit()
        return {"source_rows":src.execute("SELECT count(*) FROM manifest").fetchone()[0],
                "restored_rows":dst.execute("SELECT count(*) FROM manifest").fetchone()[0],
                "coherent":check_objects(dst,objects),
                "missing_object":check_objects(dst,{"A":objects["A"]}),
                "changed_object":check_objects(dst,objects|{"B":b"cambio"})}
    finally:
        src.close(); dst.close()

def exercise(criteria):
    if len({c["id"] for c in criteria})!=len(criteria): raise ValueError("criterio duplicado")
    counts=coverage([c["state"] for c in criteria])
    blockers=[c["id"] for c in criteria if c["critical"] and c["state"]!="PASS"]
    return counts|{"blockers":blockers,"decision":"HOLD" if blockers or counts["applicable"]==0 or
                   counts["passed"]!=counts["applicable"] else "CANDIDATO_A_REVISION"}
