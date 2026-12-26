"""Cobertura por zona, hipótesis, fuente y visibilidad real."""
def assess(expected,observed):
    return {k:("VISIBLE" if observed.get(k) is True else "BLIND" if observed.get(k) is False else "UNKNOWN") for k in expected}
