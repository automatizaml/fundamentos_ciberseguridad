"""Delta de contadores de un mismo sensor/época; reset explícito."""
def delta(prev,cur):
    if set(prev)!=set(cur) or any(type(v) is not int or v<0 for v in [*prev.values(),*cur.values()]): raise ValueError("counters")
    if any(cur[k]<v for k,v in prev.items()): return None
    return {k:cur[k]-v for k,v in prev.items()}
def ratio(handled,dropped):
    if handled<0 or dropped<0: raise ValueError("counts")
    return None if handled+dropped==0 else dropped/(handled+dropped)
