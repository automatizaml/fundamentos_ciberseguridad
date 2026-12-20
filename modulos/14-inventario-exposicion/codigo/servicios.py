"""Distingue instalación, habilitación, estado runtime y socket activation."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Servicio:
    id: str
    instalado: bool|None
    habilitado: bool|None
    activo: bool|None
    socket_activador: bool|None
    listener_observado: bool|None


def interpretar(s):
    if s.listener_observado is True:
        return "escucha_observada"
    if s.activo is True and s.listener_observado is False:
        return "activo_sin_escucha_observada"
    if s.socket_activador is True:
        return "activacion_posible_revisar"
    if s.listener_observado is None or s.activo is None or s.socket_activador is None:
        return "indeterminado"
    return "sin_escucha_observada_en_snapshot"


def demo():
    return [interpretar(Servicio("A",True,True,False,True,False)),
            interpretar(Servicio("B",True,False,True,False,True)),
            interpretar(Servicio("C",True,False,False,False,False))]


if __name__=="__main__":
    print(demo())
