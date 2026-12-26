"""Estado de controles inventariados; no inferencia de cumplimiento."""
def evaluate(expected,reported):
    return {k:("PASS" if reported.get(k) is True else "FAIL" if reported.get(k) is False else "UNKNOWN") for k in expected}
