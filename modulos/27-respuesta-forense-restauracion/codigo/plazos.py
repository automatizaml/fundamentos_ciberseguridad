"""Plazos internos parametrizados; NO interpreta Ley 21.663."""
from utc import parse
import datetime as dt
def schedule(known,now,targets):
    base,cur=parse(known),parse(now)
    if cur<base or any(type(m) is not int or m<0 for m in targets.values()): raise ValueError("clock/target")
    return {k:{"due":(base+dt.timedelta(minutes=m)).isoformat(),"state":"DUE_REVIEW" if cur>=base+dt.timedelta(minutes=m) else "PENDING"} for k,m in targets.items()}
