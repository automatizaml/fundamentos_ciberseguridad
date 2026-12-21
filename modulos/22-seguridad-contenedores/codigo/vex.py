"""Gate de vulnerabilidades ficticias; no scanner ni CVE real."""
def decide(finding,vex,now):
    if finding["severity"] not in {"low","medium","high","critical"}:return "REVISAR"
    if finding["severity"] not in {"high","critical"}:return "REVISAR"
    if vex and all(vex.get(k)==finding[k] for k in ("artifact","component","id")) and vex.get("status")=="not_affected" and vex.get("evidence") and vex.get("approved") is True and vex.get("expires",0)>now:return "EXCEPCION_REVISADA"
    return "BLOQUEAR"
def demo():
    f={"artifact":"aula-digest","component":"lib-aula","id":"LAB-22","severity":"high"}
    v=f|{"status":"not_affected","evidence":"contrato ficticio","approved":True,"expires":20}
    return {"sin":decide(f,None,10),"vigente":decide(f,v,10),"vencida":decide(f,v,20)}
if __name__=="__main__":print(demo())
