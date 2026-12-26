"""Modelo lógico de base+incrementos encadenados; no WAL nativo."""
def select(base_seq,segments,target):
    if target<base_seq: raise ValueError("target")
    if target==base_seq: return []
    last=base_seq; chosen=[]
    for s in segments:
        if s["start"]!=last+1 or s["end"]<s["start"] or not s["verified"]: raise ValueError("gap/unverified")
        chosen.append(s["id"]);last=s["end"]
        if last>=target: return chosen
    raise ValueError("target unavailable")
