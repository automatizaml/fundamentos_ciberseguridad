"""Plan de disposición, no borra índices ni ficheros."""
def decide(age,retention,hold,snapshot_verified):
    if age<0 or retention<=0: raise ValueError("age")
    if hold: return "HOLD"
    if age<retention: return "KEEP"
    return "REVIEW_DELETE" if snapshot_verified else "VERIFY_BACKUP"
