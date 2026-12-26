"""Replay de registros propios; checkpoint y duplicados al reintentar."""
def resume(records,checkpoint,limit):
    if not 0<=checkpoint<=len(records) or limit<0: raise ValueError("checkpoint")
    part=records[checkpoint:checkpoint+limit]
    return part,checkpoint+len(part)
