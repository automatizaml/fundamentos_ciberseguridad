"""Motor cerrado para reglas de aula, no equivalencia con Wazuh."""
def rule(e):
    if e.get("source")=="app" and e.get("kind")=="auth" and e.get("outcome")=="denied":
        return {"id":100260,"level":5,"reason":"denial observed"}
    if e.get("source")=="eve" and e.get("kind")=="alert":
        return {"id":100262,"level":4,"reason":"network signal"}
    return None
