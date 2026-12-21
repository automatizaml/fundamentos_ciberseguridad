"""Política parcial de jobs CI ficticios, no ejecuta acciones."""
import re
def check(job):
    errors=[]
    if job.get("event") not in {"pull_request","push_protected"}:errors.append("evento")
    if job.get("permissions")!={"contents":"read"}:errors.append("permisos")
    if job.get("runner")!="ephemeral":errors.append("runner")
    if job.get("secrets")!=[]:errors.append("secretos")
    if not isinstance(job.get("uses"),list) or not job["uses"] or any(not re.fullmatch(r"[a-z-]+/[a-z-]+@[0-9a-f]{40}",x) for x in job["uses"]):errors.append("pin")
    return errors
def demo():
    j={"event":"pull_request","permissions":{"contents":"read"},"runner":"ephemeral","secrets":[],"uses":["aula/checkout@"+"a"*40]}
    return {"pr":check(j),"mutado":check(j|{"permissions":{"contents":"write"},"uses":["aula/checkout@main"]})}
if __name__=="__main__":print(demo())
