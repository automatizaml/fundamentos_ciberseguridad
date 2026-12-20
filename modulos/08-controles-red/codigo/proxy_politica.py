"""Modelo de reverse proxy con contrato de un solo salto de confianza.
No procesa HTTP crudo; no interpreta cadenas Forwarded ni inicia conexiones.
"""
from ipaddress import ip_address,ip_network
import re

TRUSTED=("10.8.1.10/32","2001:db8:8:1::10/128")
HOST="portal.example.invalid"
RUTAS={"/salud":"salud","/api/documentos":"api"}
METODOS={"GET","HEAD"}


def decidir(peer,host,path,metodo,ip_enviada=None,confianza=TRUSTED):
    try:
        ip=ip_address(peer)
    except ValueError:
        return {"estado":400,"motivo":"peer"}
    trusted=any(ip in ip_network(n) for n in confianza)
    # Solo si el proxy anterior fue configurado para sobrescribir un IP único.
    try:
        cliente=str(ip_address(ip_enviada)) if trusted and ip_enviada is not None else str(ip)
    except (ValueError,TypeError):
        return {"estado":400,"motivo":"ip_enviada"}
    if host!=HOST:
        return {"estado":421,"motivo":"host"}
    if metodo not in METODOS:
        return {"estado":405,"motivo":"metodo"}
    # Contrato muy restrictivo: rutas canónicas exactas; sin query, %, barras dobles.
    if not isinstance(path,str) or len(path)>128 or not re.fullmatch(r"/[a-z]+(?:/[a-z]+)*",path):
        return {"estado":400,"motivo":"ruta_no_canonica"}
    if path not in RUTAS:
        return {"estado":404,"motivo":"ruta"}
    return {"estado":200,"backend":RUTAS[path],"cliente":cliente,
            "cabeceras":{"X-Forwarded-For":cliente,"Host":HOST}}


if __name__=="__main__":
    for peer,host,path,ip in [("198.51.100.4",HOST,"/salud","10.8.4.7"),
                             ("10.8.1.10",HOST,"/api/documentos","198.51.100.4"),
                             ("198.51.100.4","otro.invalid","/salud",None)]:
        print(decidir(peer,host,path,"GET",ip))
