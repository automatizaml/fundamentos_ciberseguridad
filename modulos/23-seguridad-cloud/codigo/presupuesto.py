"""Presupuesto técnico de recursos y alerta simbólica, no precios reales."""
def estimate(compute,storage,egress,backup,logs):
    values=[compute,storage,egress,backup,logs]
    if any(v<0 for v in values):raise ValueError("cuota")
    return sum(values)
def alert(spend,limit):
    if limit<=0 or spend<0:raise ValueError("presupuesto")
    return "EXCEDIDO" if spend>=limit else "ALERTA" if spend>=.8*limit else "DENTRO"
def demo():return {"unidades":estimate(25,10,8,5,2),"alerta":alert(45,50),"excedido":alert(50,50)}
if __name__=="__main__":print(demo())
