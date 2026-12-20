# E — Python y cálculos de enrutamiento

[Índice](../README.md) · [Código](../codigo) · [Pruebas](../tests/test_enrutamiento.py)

Todos los ejemplos son expresiones sobre datos ficticios, no comandos que alteren la red. Ejecutar desde el módulo con `PYTHONPATH=codigo python3 -B` en Linux/macOS; en PowerShell configurar `$env:PYTHONPATH = "codigo"` antes de iniciar Python y retirarla al terminar. Importar los módulos indicados. Las expresiones de una sección presuponen sus variables. Los resultados son predicciones del modelo, no de un router operativo.

## Prefijos y selección

Preparar `import ipaddress as ip; from rutas import Ruta, elegir, lookup, TABLA`.

| Expresión | Resultado o interpretación |
|---|---|
| `ip.ip_network("198.51.100.64/26")` | Red canónica |
| `ip.ip_network("198.51.100.71/26",strict=False)` | Normaliza a 198.51.100.64/26 |
| `ip.ip_interface("198.51.100.71/26").network` | Red de interfaz |
| `ip.ip_address("198.51.100.71") in ip.ip_network("198.51.100.64/26")` | True |
| `ip.ip_network("198.51.100.64/26").netmask` | 255.255.255.192 |
| `ip.ip_network("198.51.100.64/26").num_addresses` | 64 |
| `ip.ip_network("198.51.100.64/26").broadcast_address` | 198.51.100.127 |
| `ip.ip_network("198.51.100.64/26").subnet_of(ip.ip_network("198.51.100.0/24"))` | True |
| `int(ip.ip_address("198.51.100.71")) & int(ip.ip_network("198.51.100.64/26").netmask)` | Entero de red |
| `lookup("198.51.100.70",TABLA)["estado"]` | blackhole |
| `lookup("198.51.100.71",TABLA)["interfaz"]` | vpn |
| `lookup("198.51.100.10",TABLA)["interfaz"]` | lan |
| `lookup("203.0.113.8",TABLA)["siguiente_salto"]` | 192.0.2.1 |
| `lookup("2001:db8:7::5",TABLA)["prefijo"]` | 2001:db8:7::/64 |
| `lookup("203.0.113.8",[])` | sin_ruta |
| `[r.interfaz for r in elegir("198.51.100.7",TABLA)]` | lan |
| `ip.ip_address("100.64.1.2") in ip.ip_network("100.64.0.0/10")` | True, espacio compartido |
| `ip.ip_address("100.128.0.0") in ip.ip_network("100.64.0.0/10")` | False |
| `ip.ip_network("2001:db8:7::/64").num_addresses` | 2 elevado a 64 |
| `ip.ip_network("10.7.2.0/24").overlaps(ip.ip_network("10.7.0.0/16"))` | True; solapamiento |

## Política y topología

Preparar `from politica_rutas import resolver, REGLAS, TABLAS; from grafo_rutas import camino, G`.

| Expresión | Resultado |
|---|---|
| `resolver("10.7.2.8","203.0.113.3",0,REGLAS,TABLAS)["tabla"]` | especial |
| `resolver("10.7.2.8","198.51.100.5",0,REGLAS,TABLAS)["tabla"]` | principal, tras miss |
| `resolver("10.7.1.8","203.0.113.3",7,REGLAS,TABLAS)["estado"]` | unreachable |
| `[r.prioridad for r in sorted(REGLAS,key=lambda r:r.prioridad)]` | 50,100,1000 |
| `camino(G,"R1","R4")["costo"]` | 25 |
| `camino(G,"R1","R4")["camino"]` | R1–R2–R3–R4 |
| `camino(G,"R4","R4")["costo"]` | 0 |
| `G["R1"]["R3"]+G["R3"]["R4"]` | 40, ruta alternativa |
| `len(G)` | 4 nodos |

## Traducción simbólica

Preparar `from nat_estado import NAT, Flujo; from dnat_modelo import decidir, REGLAS as PUBLICACIONES; t=[0]; n=NAT("192.0.2.5",lambda:t[0],(40000,40001)); f=Flujo("TCP","10.7.1.8",51000,"198.51.100.10",443)`. Ejecutar las siguientes filas **en orden**; no se interactúa con netfilter.

| Expresión | Resultado |
|---|---|
| `g=n.salida(f)` | Asignación TCP ficticia |
| `g.origen` | 192.0.2.5 |
| `g.sport` | 40000 |
| `g.dport` | 443 |
| `len(n.tabla)` | 1 |
| `n.salida(f)==g` | True, reutilización |
| `n.retorno(Flujo("TCP",g.destino,g.dport,g.origen,g.sport)).destino` | 10.7.1.8 |
| `n.retorno(Flujo("TCP","203.0.113.5",443,g.origen,g.sport)) is None` | True, peer distinto |
| `t[0]=30; n.purgar()` | Eliminación por expiración |
| `len(n.tabla)` | 0 |
| `decidir(Flujo("TCP","198.51.100.10",51000,"192.0.2.5",443),PUBLICACIONES)["estado"]` | permitido_modelo |
| `decidir(Flujo("TCP","203.0.113.10",51000,"192.0.2.5",443),PUBLICACIONES)["estado"]` | denegado_modelo |
| `decidir(Flujo("TCP","198.51.100.10",51000,"192.0.2.5",5432),PUBLICACIONES)["estado"]` | sin_publicacion |

## MTU y fragmentos

Preparar `from mtu import presupuesto, fragmentos; frag=fragmentos(3000,1400)`. Cabeceras sin opciones/extensiones; túneles con sobrecarga explícitamente estimada.

| Expresión | Resultado |
|---|---|
| `1500-20-20` | MSS IPv4 1460 |
| `1500-40-20` | MSS IPv6 1440 |
| `presupuesto(1400,20,20)` | 1360 |
| `presupuesto(1400,40,8)` | 1352 |
| `presupuesto(1500,20,8,60)` | 1412, 60 B extra hipotéticos |
| `((1400-20)//8)*8` | 1376 |
| `[f["datos"] for f in frag]` | 1376,1376,248 |
| `[f["offset8"] for f in frag]` | 0,172,344 |
| `[f["total"] for f in frag]` | 1396,1396,268 |
| `[f["mf"] for f in frag]` | True,True,False |
| `sum(f["datos"] for f in frag)` | 3000 |
| `fragmentos(3000,1400,True) is None` | True, DF impide fragmentar |
| `fragmentos(1380,1400)` | Un solo datagrama |
| `min(1500,1420,1400)` | PMTU ideal del ejemplo: 1400 |

## ICMP y PCAP

Preparar `import struct; from icmp_binario import mensaje, leer, checksum; from pcap_ruta import muestra, tramas; q=mensaje(8,0,struct.pack("!HH",7,1),b"SAD-DEMO"); frames=tramas()`. No abrir sockets.

| Expresión | Resultado |
|---|---|
| `q.hex(" ")` | Bytes echo tipo 8 |
| `leer(q)["id"]` | 7 |
| `leer(q)["secuencia"]` | 1 |
| `leer(q)["valido"]` | True |
| `checksum(q)` | 0 |
| `len(muestra())` | 1882 |
| `[len(f) for f in frames]` | 60,60,60,70,1442,70 |
| `struct.unpack_from("!H",frames[4],16)[0]` | 1428, IP Total Length |
| `frames[2][22]` | TTL 1 |
| `frames[2][:6].hex(":")` | MAC gateway ficticio |
| `frames[3][34]` | ICMP 11 |
| `frames[5][35]` | ICMP código 4 |
| `leer(frames[5][34:70])["mtu"]` | 1400 |
| `frames[3][42:70]==frames[2][14:42]` | True, cita |
| `all(checksum(f[14:34])==0 for f in frames)` | True, checksums IPv4 |

## Diagnóstico

Preparar `from diagnostico import analizar`. El modelo describe un intento HTTPS nuevo, no demuestra causas.

| Expresión | Resultado |
|---|---|
| `analizar(dict(dns=True,ruta=True,tcp=False,tls=None,http=None))["fase"]` | tcp |
| `analizar(dict(dns=True,ruta=None,tcp=None,tls=None,http=None))["estado"]` | evidencia_incompleta |
| `analizar(dict(dns=True,ruta=True,tcp=False,tls=True,http=True))["estado"]` | inconsistente |
| `analizar(dict(dns=True,ruta=True,tcp=True,tls=True,http=False))["fase"]` | http |
| `analizar(dict(dns=True,ruta=True,tcp=True,tls=True,http=True))["estado"]` | fases_observadas |

**Advertencia:** no asumir que el resultado de un modelo representa una configuración válida de Linux, un firewall, OSPF, BGP ni un servicio real. Los cálculos de tamaños presuponen la encapsulación declarada; medir y validar en laboratorio autorizado.
