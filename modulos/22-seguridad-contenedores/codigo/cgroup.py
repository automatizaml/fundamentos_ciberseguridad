"""Presupuesto simbólico cgroup v2; no modifica cgroups."""
def cpu(quota,period):
    if period<=0 or (quota is not None and quota<=0):raise ValueError("periodo/cuota")
    return None if quota is None else quota/period
def memory(current,high,maximum):
    if not 0<=high<=maximum or current<0:raise ValueError("presupuesto")
    return "SOBRE_MAX" if current>maximum else "PRESION" if current>high else "DENTRO"
def budget(total,reserve,limits):
    if total<0 or reserve<0 or any(x<0 for x in limits):raise ValueError("presupuesto")
    return total-reserve-sum(limits)
def demo():return {"cpu_equivalente":cpu(150000,100000),"memoria":memory(900,800,1024),"reserva_restante_mib":budget(4096,1024,[512,1024,1024])}
if __name__=="__main__":print(demo())
