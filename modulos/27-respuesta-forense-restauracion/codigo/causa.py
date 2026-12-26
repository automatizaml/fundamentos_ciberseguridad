"""Acciones correctivas por causa hipotética y prueba de eficacia."""
def closure(items):
    pending=sorted(x["id"] for x in items if not (x.get("owner") and x.get("due") and x.get("retest") is True and x.get("evidence")))
    return {"state":"REVIEW_CLOSE" if not pending and items else "PENDING","pending":pending}
