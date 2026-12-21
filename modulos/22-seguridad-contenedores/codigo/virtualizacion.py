"""Decisión sintética de frontera de aislamiento, no benchmark."""
def decide(untrusted,tenant_kernel,devices,overhead_ok):
    if tenant_kernel or untrusted:
        return "VM" if overhead_ok else "REVISAR_CAPACIDAD"
    if devices:return "REVISAR_DISPOSITIVOS"
    return "CONTENEDOR_EVALUAR"
def demo():return {"parseador_no_confiable":decide(True,False,False,True),"api":decide(False,False,False,True),"sin_capacidad":decide(True,False,False,False)}
if __name__=="__main__":print(demo())
