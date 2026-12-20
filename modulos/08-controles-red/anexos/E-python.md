# E — Expresiones Python, cálculos y políticas

[Índice](../README.md) · [Referencias](../../../docs/referencias.md)

Ejemplos sobre modelos propios, offline. Desde módulo, iniciar Python con PYTHONPATH=codigo (Linux/macOS) o configurar PYTHONPATH de sesión PowerShell a codigo; retirar después. Cada sección importa sus módulos y variables. Las filas de mutación se ejecutan en orden cuando se indica. Estas expresiones no prueban kernel, VPN, WAF ni firewall real. Los programas y suite se ejecutaron; las 88 expresiones de este catálogo se ejecutaron sin excepción en sus contextos (no equivale a verificar cada interpretación independientemente). R55, R38, R95, R96, R102.

## Prefijos y regla inicial

Preparar: import ipaddress as ip; from dataclasses import replace; import politica as p; import auditar_reglas as a; f=p.Paquete('198.51.100.4','192.0.2.10','tcp','input',443,51000); r=p.REGLAS[0].

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `ip.ip_address("10.8.4.7") in ip.ip_network("10.8.4.0/24")` | True. |
| `ip.ip_network("10.8.2.0/24").subnet_of(ip.ip_network("10.8.0.0/16"))` | True. |
| `ip.ip_network("10.8.4.0/24").overlaps(ip.ip_network("10.8.2.0/24"))` | False. |
| `ip.ip_network("2001:db8:8:4::/64").subnet_of(ip.ip_network("2001:db8:8::/48"))` | True. |
| `ip.ip_address("0.0.0.0").is_unspecified` | True, wildcard. |
| `ip.ip_address("::").is_unspecified` | True, wildcard v6. |
| `ip.ip_address("127.0.0.1").is_loopback` | True, contexto local. |
| `ip.ip_address("::1").is_loopback` | True. |
| `r.coincide(f)` | True. |
| `p.decidir(f,p.REGLAS)["accion"]` | allow. |
| `p.decidir(replace(f,dport=22),p.REGLAS)["regla"]` | default. |
| `p.decidir(replace(f,proto="udp"),p.REGLAS)["accion"]` | deny. |
| `p.decidir(replace(f,cadena="forward"),p.REGLAS)["accion"]` | deny. |
| `p.decidir(f,[])["accion"]` | deny. |
| `p.decidir(f,[replace(r,id="deny",accion="deny"),r])["regla"]` | deny. |
| `a.cubre(r,replace(r,id="b",src="198.51.100.0/24"))` | True. |
| `a.cubre(r,replace(r,id="b",puertos=(442,444)))` | False. |
| `a.cubre(r,replace(r,id="b",proto="udp"))` | False. |
| `a.auditar([r,replace(r,id="b",accion="deny")])[0]["tipo"]` | conflicto. |
| `a.auditar([r,replace(r,id="b")])[0]["tipo"]` | redundante. |
| `len(a.auditar([p.REGLAS[0],p.REGLAS[1]]))` | 0; familias distintas. |
| `20*19//2` | 190 comparaciones máximo para veinte reglas. |

## Estado

Preparar: from estado import Estado, Flujo; t=[0]; e=Estado(lambda:t[0],capacidad=1); f=Flujo('app','tcp','10.8.2.10',51000,'10.8.3.20',5432). Secuencial.

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `f.reverso().src` | 10.8.3.20. |
| `f.reverso().dport` | 51000. |
| `f.reverso().reverso()==f` | True. |
| `e.procesar(f,"ACK",True)` | denegado_sin_estado. |
| `e.procesar(f,"SYN",True)` | nuevo. |
| `e.tabla[f][0]` | SYN. |
| `e.procesar(f.reverso(),"SYNACK")` | permitido_estado. |
| `e.procesar(f,"ACK")` | permitido_estado. |
| `e.tabla[f][0]` | EST. |
| `e.procesar(f.reverso(),"DATOS")` | permitido_estado. |
| `e.procesar(replace(f,sport=51001),"SYN",True)` | denegado_capacidad (replace importado arriba). |
| `len(e.tabla)` | 1. |
| `t[0]=30; e.procesar(f.reverso(),"DATOS")` | denegado_sin_estado. |
| `len(e.tabla)` | 0. |

## Segmentación, prefijos VPN y MTU

Preparar: import segmentacion as s; import wg_prefijos as w.

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `len(s.REQUERIDOS)` | 5. |
| `len(s.PROHIBIDOS)` | 5. |
| `s.verificar(s.REQUERIDOS)` | Todos los grupos vacíos. |
| `s.verificar(set())["faltantes"]` | Cinco aristas. |
| `s.verificar(s.REQUERIDOS \| {s.Arista("proxy","datos","postgres-tls")})["prohibidos"]` | Proxy→datos. |
| `s.verificar(s.REQUERIDOS \| {s.Arista("proxy","gestion","ssh")})["sin_justificacion"]` | Extra. |
| `w.seleccionar("10.8.2.7",w.PEERS)` | sede. |
| `w.seleccionar("10.8.4.7",w.PEERS)` | gestion. |
| `w.seleccionar("2001:db8:8:4::7",w.PEERS)` | gestion. |
| `w.seleccionar("203.0.113.7",w.PEERS) is None` | True. |
| `w.acepta_origen("sede","10.8.4.7",w.PEERS)` | False. |
| `w.acepta_origen("gestion","10.8.4.7",w.PEERS)` | True. |
| `1500-80` | 1420 B IP interior para sobrecarga hipotética 80. |
| `1500-80-20-20` | MSS v4 1380 sin opciones. |
| `1500-80-40-20` | MSS v6 1360 sin extensiones. |
| `1500-80-40-8` | Payload UDPv6 1372 hipotético. |

## Proxy política

Preparar: import proxy_politica as q. No ejecuta HTTP; para loopback ver lab G.

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `q.decidir("198.51.100.4",q.HOST,"/salud","GET")["estado"]` | 200 lógico. |
| `q.decidir("198.51.100.4",q.HOST,"/salud","GET","10.8.4.7")["cliente"]` | 198.51.100.4, ignora cabecera. |
| `q.decidir("10.8.1.10",q.HOST,"/salud","GET","198.51.100.4")["cliente"]` | 198.51.100.4, contrato de peer. |
| `q.decidir("10.8.1.10",q.HOST,"/salud","GET","192.0.2.1, 192.0.2.2")["estado"]` | 400. |
| `q.decidir("198.51.100.4","otro.invalid","/salud","GET")["estado"]` | 421. |
| `q.decidir("198.51.100.4",q.HOST,"/salud","POST")["estado"]` | 405. |
| `q.decidir("198.51.100.4",q.HOST,"/otra","GET")["estado"]` | 404. |
| `q.decidir("198.51.100.4",q.HOST,"/api/documentos","HEAD")["backend"]` | api. |
| `q.decidir("2001:db8:8:1::10",q.HOST,"/salud","HEAD","2001:db8:9::7")["cliente"]` | IPv6 declarada verificada por contrato supuesto. |
| `q.decidir("198.51.100.4",q.HOST,"/salud","GET")["cabeceras"]["X-Forwarded-For"]` | IP regenerada. |

## Cuota por clave

Preparar: from limite import Limite; t=[0]; lim=Limite(lambda:t[0],capacidad=3,tasa=1,max_claves=1,retencion=10). Filas secuenciales.

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `lim.permitir("a")["tokens"]` | 2. |
| `lim.permitir("a")["tokens"]` | 1. |
| `lim.permitir("a")["tokens"]` | 0. |
| `lim.permitir("a")["permitido"]` | False. |
| `lim.permitir("b")["motivo"]` | capacidad. |
| `t[0]=2; lim.permitir("a",2)["permitido"]` | True. |
| `lim.tabla["a"][0]` | 0. |
| `t[0]=12; lim.permitir("b")["tokens"]` | 2, expira a. |
| `min(5,1+2*1)` | 3 tokens con B5, r2 y dt1. |
| `3*2` | 6 tokens de ráfaga si dos instancias independientes de B3; no cuota global. |

## Zero Trust, eventos y exposición

Preparar: import zero_trust as z; import eventos as ev; import exposicion as ex; c=z.Contexto('u-7','empresa-a','firmante',True,True,True,False,120,'bajo'); d=z.Recurso('d1','empresa-a','documento').

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `z.decidir(c,d,"firmar",50)` | (True, permitido). |
| `z.decidir(c,replace(d,tenant="empresa-b"),"leer",50)` | (False, tenant). |
| `z.decidir(c,d,"leer",119)` | True y permitido. |
| `z.decidir(c,d,"leer",120)` | False y sesion. |
| `z.decidir(replace(c,mfa=False),d,"firmar",50)` | False y mfa. |
| `z.decidir(replace(c,rol="lector"),d,"firmar",50)` | False y permiso. |
| `z.decidir(replace(c,revocado=True),d,"leer",50)` | False y sesion. |
| `z.decidir(replace(c,riesgo="desconocido"),d,"leer",50)` | False y riesgo_o_desconocido. |
| `ev.validar(ev.FIXTURE[0])["punto"]` | edge. |
| `sum(ev.resumir(ev.FIXTURE)[0].values())` | 5 registros. |
| `ev.resumir(ev.FIXTURE)[1]["s1"][-1]` | (3,pdp,deny). |
| `ex.clasificar(ex.Servicio("db","::",5432,"tcp",True))` | revisar_publicacion_fuera_contrato. |
| `ex.clasificar(ex.Servicio("proxy","0.0.0.0",443,"tcp",True))` | revisar_wildcard. |
| `ex.clasificar(ex.Servicio("api","127.0.0.1",8000,"tcp",False))` | loopback_declarado. |
| `ex.clasificar(ex.Servicio("ssh","10.8.4.10",22,"tcp",False))` | gestion_declarada. |
| `4/5*100` | 80% cobertura de cinco requeridos si cuatro verificados. |

**Total:** 88 ejemplos. No aplicar cambios de configuración como parte de esta unidad.
