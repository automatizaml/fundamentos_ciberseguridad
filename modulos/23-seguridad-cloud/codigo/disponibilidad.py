"""Aritmética de presupuesto de error/serie/paralelo bajo supuestos explícitos."""
def downtime(minutes,slo):
    if minutes<0 or not 0<=slo<=1:raise ValueError("rango")
    return minutes*(1-slo)
def series(values):
    a=1
    for v in values:
        if not 0<=v<=1:raise ValueError("rango")
        a*=v
    return a
def parallel(values):
    return 1-series([1-v for v in values])
def demo():return {"minutos_30d_999":round(downtime(30*24*60,.999),2),"serie":round(series([.999,.999]),6),"paralelo_independiente":round(parallel([.99,.99]),6)}
if __name__=="__main__":print(demo())
