"""Compara observaciones sintéticas de IP/MAC con referencia autorizada."""
import ipaddress as ip
import re
import json

MAC = re.compile(r"(?:[0-9a-f]{2}:){5}[0-9a-f]{2}", re.ASCII)


def clave(vlan, direccion, mac):
    if type(vlan) is not int or not 1 <= vlan <= 4094:
        raise ValueError("VLAN inválida")
    if type(direccion) is not str:
        raise ValueError("dirección debe ser texto")
    a = ip.IPv4Address(direccion)
    if type(mac) is not str or not MAC.fullmatch(mac):
        raise ValueError("MAC inválida")
    return (vlan, str(a)), mac


def revisar(referencia: list[tuple], observaciones: list[tuple]) -> list[dict]:
    if len(referencia) > 64 or len(observaciones) > 64:
        raise ValueError("capacidad de laboratorio superada")
    esperado = {}
    for v, a, m in referencia:
        k, mac = clave(v, a, m)
        if k in esperado:
            raise ValueError("referencia duplicada")
        esperado[k] = mac
    resultado = []
    for v, a, m in observaciones:
        k, mac = clave(v, a, m)
        if k not in esperado:
            estado = "sin_referencia"
        elif esperado[k] == mac:
            estado = "coincide"
        else:
            estado = "revisar_cambio"
        resultado.append({"vlan": k[0], "ip": k[1], "estado": estado})
    return resultado


REFERENCIA = [(10, "192.0.2.1", "02:00:00:00:00:01"),
              (20, "192.0.2.1", "02:00:00:00:00:02")]
OBSERVACIONES = [(10, "192.0.2.1", "02:00:00:00:00:01"),
                 (20, "192.0.2.1", "02:00:00:00:00:03"),
                 (10, "192.0.2.5", "02:00:00:00:00:04")]


if __name__ == "__main__":
    print(json.dumps(revisar(REFERENCIA, OBSERVACIONES), indent=2, ensure_ascii=False))
