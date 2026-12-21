"""Decisión canary sobre contadores sintéticos; no genera solicitudes ni despliega."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Ventana:
    solicitudes:int
    errores:int
    latencia_p95_ms:int
    aislamiento_ok:bool
def decidir(v,compatible,restore_verificado):
    if (type(v.solicitudes) is not int or type(v.errores) is not int or type(v.latencia_p95_ms) is not int
       or not 0<=v.errores<=v.solicitudes or v.latencia_p95_ms<0 or type(v.aislamiento_ok) is not bool):
        raise ValueError("métricas")
    if not v.aislamiento_ok:return "DETENER"
    if compatible is not True or restore_verificado is not True:return "NO_INICIAR"
    if v.solicitudes<100:return "MUESTRA_INSUFICIENTE"
    if v.errores*100>v.solicitudes or v.latencia_p95_ms>250:return "REVISAR_REVERSIÓN"
    return "CANDIDATO_CONTINUAR"
def ejemplo():
    return [decidir(Ventana(200,1,150,True),True,True),decidir(Ventana(200,4,150,True),True,True),
            decidir(Ventana(10,0,100,True),True,True)]
if __name__=="__main__":print(ejemplo())
