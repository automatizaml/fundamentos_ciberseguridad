"""Filtrado servidor de aula, no DLS de OpenSearch."""
def visible(records,principal,requested):
    if not principal.get("tenants") or requested not in principal["tenants"]:
        raise PermissionError("scope")
    allowed={"id","tenant","kind","timestamp"}
    return [{k:v for k,v in e.items() if k in allowed} for e in records if e.get("tenant")==requested]
