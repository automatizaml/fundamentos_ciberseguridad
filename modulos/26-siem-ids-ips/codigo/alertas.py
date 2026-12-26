"""Agrupa avisos de reglas sin borrar evidencia original."""
def group(rows):
    groups={}
    for e in rows:
        k=(e["tenant"],e["asset"],e["rule_id"],e["window"])
        groups.setdefault(k,set()).add(e["event_id"])
    return {k:sorted(v) for k,v in groups.items()}
