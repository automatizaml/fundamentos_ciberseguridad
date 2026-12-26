"""RPO/RTO observados contra objetivos, en segundos."""
from utc import parse
def evaluate(incident,restore_point,reopened,goal_rpo,goal_rto):
    if min(goal_rpo,goal_rto)<0: raise ValueError("goals")
    i,p,r=map(parse,(incident,restore_point,reopened)); loss=(i-p).total_seconds(); duration=(r-i).total_seconds()
    if min(loss,duration)<0: raise ValueError("order")
    return {"rpo_seconds":loss,"rto_seconds":duration,"rpo_ok":loss<=goal_rpo,"rto_ok":duration<=goal_rto}
