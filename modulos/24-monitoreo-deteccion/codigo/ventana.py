"""Ventana por event-time, watermark y atrasos; no framework de streaming."""
class Window:
    def __init__(self,width,lateness):
        if width<=0 or lateness<0:raise ValueError("ventana")
        self.width=width;self.late=lateness;self.max_time=None;self.bins={}
    def put(self,t):
        if self.max_time is not None and t<self.max_time-self.late:return "LATE"
        self.max_time=t if self.max_time is None else max(self.max_time,t)
        start=(t//self.width)*self.width;self.bins[start]=self.bins.get(start,0)+1
        return "OK"
    def closed(self):
        if self.max_time is None:return {}
        return {k:v for k,v in self.bins.items() if k+self.width<=self.max_time-self.late}
def demo():
    w=Window(60,15);results=[w.put(t) for t in [0,55,70,61,20,90]]
    return {"status":results,"closed":w.closed(),"open":w.bins}
if __name__=="__main__":print(demo())
