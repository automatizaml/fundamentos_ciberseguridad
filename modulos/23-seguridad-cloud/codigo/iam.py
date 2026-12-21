"""Evaluador cerrado de políticas de aula: NO motor IAM de proveedor."""
RULES=[{"effect":"Allow","principal":"api","action":"Get","resource":"doc-a","env":"prod"},{"effect":"Deny","principal":"api","action":"Get","resource":"doc-a","env":"blocked"}]
FIELDS=("principal","action","resource","env")
def decide(rules,req,boundary,org):
    if set(req)!=set(FIELDS):return "DENY"
    matches=[r for r in rules if all(r.get(k)==req[k] for k in FIELDS)]
    if any(r.get("effect")=="Deny" for r in matches):return "EXPLICIT_DENY"
    if (req["action"],req["resource"]) not in boundary or req["action"] not in org:return "LIMIT_DENY"
    return "ALLOW" if any(r.get("effect")=="Allow" for r in matches) else "IMPLICIT_DENY"
def demo():
    req=dict(principal="api",action="Get",resource="doc-a",env="prod");boundary={("Get","doc-a")}
    return {"allow":decide(RULES,req,boundary,{"Get"}),"boundary":decide(RULES,req,set(),{"Get"}),"deny":decide(RULES+[RULES[0]|{"effect":"Deny"}],req,boundary,{"Get"}),"other":decide(RULES,req|{"principal":"worker"},boundary,{"Get"})}
if __name__=="__main__":print(demo())
