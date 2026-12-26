"""Planeación de auditoría de aula; no accede a servicios ni autentica aprobaciones."""
import datetime as dt,math,random
from collections import defaultdict
def utc(s):
    if not isinstance(s,str):raise ValueError("timestamp")
    v=dt.datetime.fromisoformat(s.replace("Z","+00:00"))
    if v.tzinfo is None:raise ValueError("offset required")
    return v.astimezone(dt.timezone.utc)
def scope(request,authorization,now):
    if authorization.get("approved") is not True or not authorization.get("owner") or not request.get("reviewer") or authorization.get("owner")==request.get("reviewer"):return "HOLD_AUTH"
    if utc(now)>=utc(authorization["expires"]):return "EXPIRED"
    if any(request.get(k)!=authorization.get(k) for k in ("environment","tenant")):return "OUT_OF_SCOPE"
    if request.get("asset") not in authorization.get("assets",[]):return "OUT_OF_SCOPE"
    if request.get("method") not in authorization.get("methods",[]):return "OUT_OF_SCOPE"
    return "PLAN_ONLY"
def matrix(criteria,assets):
    """Cobertura de criterios por tipo de activo, sin afirmar cumplimiento."""
    if len({x["id"] for x in criteria})!=len(criteria):raise ValueError("duplicate criterion")
    if len({x["id"] for x in assets})!=len(assets):raise ValueError("duplicate asset")
    return sorted((c["id"],a["id"]) for c in criteria for a in assets if a["type"] in c["types"])
def sample(population,k,seed):
    if type(k)!=int or k<0 or k>len(population) or len(set(population))!=len(population):raise ValueError("size or duplicate")
    return sorted(random.Random(seed).sample(sorted(population),k))
def stratified(rows,quotas,seed):
    groups=defaultdict(list)
    for r in rows:groups[r["group"]].append(r["id"])
    ids=[r["id"] for r in rows]
    if len(set(ids))!=len(ids) or set(groups)!=set(quotas):raise ValueError("frame/quotas")
    return {g:sample(v,quotas[g],f"{seed}:{g}") for g,v in sorted(groups.items())}
def zero_upper(n,confidence=.95):
    """Exact upper one-sided bound, 0 failures, independent Bernoulli model."""
    if type(n)!=int or n<1 or isinstance(confidence,bool) or not 0<confidence<1:raise ValueError("domain")
    return 1-(1-confidence)**(1/n)
def deadline(now,due,status):
    if status=="CLOSED_VERIFIED":return "CLOSED"
    return "OVERDUE" if utc(now)>utc(due) else "OPEN"
