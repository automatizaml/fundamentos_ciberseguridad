"""Comprobación de conteos y sumas de unidades enteras por ámbito."""
def totals(rows):
    result={}
    for r in rows:
        if type(r["units"]) is not int or not r["tenant"]: raise ValueError("type")
        n,units=result.get(r["tenant"],(0,0))
        result[r["tenant"]]=(n+1,units+r["units"])
    return result
def compare(expected,actual):
    a,b=totals(expected),totals(actual)
    return sorted(k for k in a.keys()|b.keys() if a.get(k)!=b.get(k))
