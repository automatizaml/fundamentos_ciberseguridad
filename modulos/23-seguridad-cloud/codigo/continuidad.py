"""Cálculo RPO/RTO sobre unidades explícitas, sin SLA comercial."""
def assess(failure,last,stages,rpo,rto):
    if any(v<0 for v in stages) or failure<last or min(rpo,rto)<0:raise ValueError("tiempo")
    loss=failure-last;duration=sum(stages)
    return {"loss_min":loss,"restore_min":duration,"rpo_ok":loss<=rpo,"rto_ok":duration<=rto}
def demo():return assess(600,590,[5,10,25,15],15,60)
if __name__=="__main__":print(demo())
