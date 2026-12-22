"""Máquina de estados didáctica: inactive/pending/firing/no_data, reloj monotónico."""
class Alert:
    def __init__(self,hold):
        if hold<0:raise ValueError("duración")
        self.hold=hold;self.start=None;self.prev=None
    def step(self,t,condition):
        if self.prev is not None and t<=self.prev:raise ValueError("tiempo")
        if condition not in (True,False,None):raise ValueError("estado")
        self.prev=t
        if condition is None:self.start=None;return "NO_DATA"
        if not condition:self.start=None;return "INACTIVE"
        if self.start is None:self.start=t
        return "FIRING" if t-self.start>=self.hold else "PENDING"
def demo():
    a=Alert(60)
    return [a.step(t,c) for t,c in [(0,True),(30,True),(60,True),(90,None),(120,True),(180,True),(210,False)]]
if __name__=="__main__":print(demo())
