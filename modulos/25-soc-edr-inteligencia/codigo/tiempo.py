"""Ventana medio abierta para observaciones CTI y análisis retrospectivo."""
def select(events,now,lookback):
    if lookback<=0:raise ValueError("window")
    return [e["id"] for e in events if now-lookback<=e["time"]<now]
def demo():return {"selected":select([{"id":"old","time":0},{"id":"edge","time":10},{"id":"in","time":15},{"id":"future","time":20}],20,10)}
if __name__=="__main__":print(demo())
