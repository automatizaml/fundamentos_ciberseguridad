"""No confundir ausencia de eventos con estado sano."""
def status(now,last,expected,loss):
    if expected<=0 or loss<0: raise ValueError("bad measurement")
    if last is None: return "UNKNOWN"
    if last>now: return "CLOCK_REVIEW"
    if now-last>expected*2: return "BLIND"
    if loss>0: return "DEGRADED"
    return "HEARTBEAT_OK"
