"""Modelo de tránsito IP: RIB/FIB ya instalada, TTL y PMTU. No envía paquetes."""
import ipaddress as ip
from rutas import Ruta,lookup


def simular(origen,destino,ttl,largo,df,routers,inicio,enlaces,max_saltos=16):
    src,dst=ip.ip_address(origen),ip.ip_address(destino)
    if src.version!=dst.version: raise ValueError("familia")
    minimo=20 if src.version==4 else 40
    if type(ttl) is not int or not 1<=ttl<=255 or type(largo) is not int or not minimo<=largo<=65535 or type(df) is not bool:
        raise ValueError("parámetros IP inválidos")
    if type(max_saltos) is not int or not 1<=max_saltos<=64: raise ValueError("límite")
    pasos=[];actual=inicio
    for _ in range(max_saltos):
        if actual=="DESTINO": return {"estado":"entregado_modelo","ttl":ttl,"pasos":pasos}
        if actual not in routers: raise ValueError("router desconocido")
        r=lookup(dst,routers[actual])
        if r["estado"]!="unicast":
            pasos.append({"router":actual,"ttl_in":ttl,"decision":r["estado"]})
            return {"estado":r["estado"],"pasos":pasos}
        p={"router":actual,"ttl_in":ttl,"prefijo":r["prefijo"],"interfaz":r["interfaz"]}
        pasos.append(p)
        if ttl<=1:
            p["decision"]="tiempo_excedido";return {"estado":"tiempo_excedido","pasos":pasos}
        if (actual,r["interfaz"]) not in enlaces: raise ValueError("enlace no modelado")
        proximo,mtu=enlaces[actual,r["interfaz"]]
        if type(mtu) is not int or mtu<minimo: raise ValueError("MTU inválida")
        p["mtu"]=mtu
        if largo>mtu:
            if src.version==6 or df:
                p["decision"]="packet_too_big" if src.version==6 else "fragmentacion_necesaria"
            else: p["decision"]="requeriria_fragmentacion_ipv4"
            return {"estado":p["decision"],"mtu":mtu,"pasos":pasos}
        ttl-=1;p["ttl_out"]=ttl;p["decision"]="reenviado"
        actual=proximo
    if actual=="DESTINO": return {"estado":"entregado_modelo","ttl":ttl,"pasos":pasos}
    return {"estado":"limite_simulacion","pasos":pasos}


ROUTERS={"R1":[Ruta("203.0.113.0/24","a","192.0.2.2")],
         "R2":[Ruta("203.0.113.0/24","b")]}
ENLACES={("R1","a"):("R2",1500),("R2","b"):("DESTINO",1400)}


if __name__=="__main__":
    for ttl,largo in [(64,1200),(1,1200),(64,1450)]:
        print(simular("192.0.2.10","203.0.113.20",ttl,largo,True,ROUTERS,"R1",ENLACES))
