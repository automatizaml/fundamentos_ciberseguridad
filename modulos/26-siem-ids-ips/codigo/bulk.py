"""Clasifica resultados por item de bulk simulado, no efectúa HTTP."""
def classify(items):
    result={"ok":[],"retry":[],"reject":[]}
    for item in items:
        s=item["status"]; i=item["id"]
        if type(s) is not int or not 100<=s<=599: raise ValueError("status")
        result["ok" if 200<=s<300 else "retry" if s in {429,502,503,504} else "reject"].append(i)
    return result
