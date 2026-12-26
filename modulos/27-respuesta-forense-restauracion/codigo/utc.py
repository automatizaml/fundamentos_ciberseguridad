"""UTC con zona explícita, ventanas cerradas para incertidumbre."""
import datetime as dt
def parse(value):
    x=dt.datetime.fromisoformat(value.replace("Z","+00:00"))
    if x.tzinfo is None or x.utcoffset() is None: raise ValueError("timezone")
    return x.astimezone(dt.timezone.utc)
def interval(value,offset_seconds,uncertainty):
    if uncertainty<0: raise ValueError("uncertainty")
    center=parse(value)-dt.timedelta(seconds=offset_seconds)
    return (center-dt.timedelta(seconds=uncertainty),center+dt.timedelta(seconds=uncertainty))
def order(a,b):
    return "A_BEFORE_B" if a[1]<b[0] else "B_BEFORE_A" if b[1]<a[0] else "OVERLAP"
