# B — Direcciones, DNS, publicaciones y capas

[Volver al módulo](../README.md)

Desde la raíz del módulo, solo objetos sintéticos. Inicia `PYTHONPATH=codigo python3 -Bi anexos/preparacion.py` y pega una expresión por vez. Las salidas se obtuvieron con Python 3.12; son resultados de este modelo, no de infraestructura real. Los identificadores y dominios son ficticios.

## Clasificación IP

| Expresión | Resultado verificado | Lectura |
|---|---|---|
| `d.clase('127.0.0.1')` | `'loopback'` | IPv4 loopback |
| `d.clase('127.0.0.2')` | `'loopback'` | Otra dirección loopback |
| `d.clase('::1')` | `'loopback'` | IPv6 loopback |
| `d.clase('0.0.0.0')` | `'no_es_destino'` | Comodín no destino |
| `d.clase('::')` | `'no_es_destino'` | Comodín IPv6 |
| `d.clase('192.0.2.10')` | `'documentacion'` | TEST-NET-1 |
| `d.clase('198.51.100.10')` | `'documentacion'` | TEST-NET-2 |
| `d.clase('203.0.113.10')` | `'documentacion'` | TEST-NET-3 |
| `d.clase('2001:db8::1')` | `'documentacion'` | Documentación IPv6 |
| `d.clase('10.0.0.3')` | `'rfc1918'` | RFC1918 |
| `d.clase('172.16.0.3')` | `'rfc1918'` | RFC1918 |
| `d.clase('192.168.0.3')` | `'rfc1918'` | RFC1918 |
| `d.clase('100.64.0.1')` | `'compartida_cgn'` | Compartida CGN |
| `d.clase('169.254.0.1')` | `'enlace_local'` | Enlace local |
| `d.clase('fe80::1')` | `'enlace_local'` | Enlace local v6 |
| `d.clase('fd00::1')` | `'ula'` | ULA |
| `d.clase('224.0.0.1')` | `'multicast'` | Multicast |

## Bind lógico

| Expresión | Resultado verificado | Lectura |
|---|---|---|
| `d.admite(bind,'N1','127.0.0.1',8080,'tcp').value` | `'si'` | Evaluación del objeto N1, 127.0.0.1 / tcp; namespace N1 |
| `d.admite(bind,'N1','127.0.0.2',8080,'tcp').value` | `'no'` | Evaluación del objeto N1, 127.0.0.2 / tcp; namespace N1 |
| `d.admite(bind,'N1','192.0.2.10',8080,'tcp').value` | `'no'` | Evaluación del objeto N1, 192.0.2.10 / tcp; namespace N1 |
| `d.admite(bind,'N2','127.0.0.1',8080,'tcp').value` | `'no'` | Evaluación del objeto N1, 127.0.0.1 / tcp; namespace N2 |
| `d.admite(bind,'N1','127.0.0.1',8081,'tcp').value` | `'no'` | Evaluación del objeto N1, 127.0.0.1 / tcp; namespace N1 |
| `d.admite(bind,'N1','127.0.0.1',8080,'udp').value` | `'no'` | Evaluación del objeto N1, 127.0.0.1 / udp; namespace N1 |
| `d.admite(d.Bind('N1','::',8080,'tcp',True),'N1','192.0.2.10',8080,'tcp').value` | `'no'` | V6ONLY=True, no tráfico |
| `d.admite(d.Bind('N1','::',8080,'tcp',False),'N1','192.0.2.10',8080,'tcp').value` | `'si'` | V6ONLY=False, no tráfico |
| `d.admite(d.Bind('N1','::',8080,'tcp',None),'N1','192.0.2.10',8080,'tcp').value` | `'indeterminado'` | V6ONLY=None, no tráfico |

## DNS local

| Expresión | Resultado verificado | Lectura |
|---|---|---|
| `dns.resolver(reg,'portal.lab.test',0,'A')` | `('conocido', ('192.0.2.10',))` | Snapshot t=0, familia A |
| `dns.resolver(reg,'portal.lab.test',20,'A')` | `('conocido', ('192.0.2.10',))` | Snapshot t=20, familia A |
| `dns.resolver(reg,'portal.lab.test',29,'A')` | `('conocido', ('192.0.2.10',))` | Snapshot t=29, familia A |
| `dns.resolver(reg,'portal.lab.test',30,'A')` | `('conocido', ('192.0.2.10',))` | Snapshot t=30, familia A |
| `dns.resolver(reg,'portal.lab.test',59,'A')` | `('conocido', ('192.0.2.10',))` | Snapshot t=59, familia A |
| `dns.resolver(reg,'portal.lab.test',60,'A')` | `('vencido', ())` | Snapshot t=60, familia A |
| `dns.resolver(reg,'portal.lab.test',61,'A')` | `('vencido', ())` | Snapshot t=61, familia A |
| `dns.resolver(reg,'portal.lab.test',0,'AAAA')` | `('conocido', ('2001:db8::10',))` | Snapshot t=0, familia AAAA |
| `dns.resolver(reg,'portal.lab.test',20,'AAAA')` | `('conocido', ('2001:db8::10',))` | Snapshot t=20, familia AAAA |
| `dns.resolver(reg,'portal.lab.test',29,'AAAA')` | `('conocido', ('2001:db8::10',))` | Snapshot t=29, familia AAAA |
| `dns.resolver(reg,'portal.lab.test',30,'AAAA')` | `('vencido_familia', ())` | Snapshot t=30, familia AAAA |
| `dns.resolver(reg,'portal.lab.test',59,'AAAA')` | `('vencido_familia', ())` | Snapshot t=59, familia AAAA |
| `dns.resolver(reg,'portal.lab.test',60,'AAAA')` | `('vencido', ())` | Snapshot t=60, familia AAAA |
| `dns.resolver(reg,'portal.lab.test',61,'AAAA')` | `('vencido', ())` | Snapshot t=61, familia AAAA |
| `dns.normalizar('PORTAL.LAB.TEST.')` | `'portal.lab.test.'` | Normalización local |
| `dns.resolver(reg,'otro.lab.test',20)` | `('sin_dato', ())` | No hay dato |
| `dns.resolver(reg,'portal.lab.test',20,'AAAA')[1]` | `('2001:db8::10',)` | Direcciones IPv6 del fixture |

## Servicios y mapeos

| Expresión | Resultado verificado | Lectura |
|---|---|---|
| `p.clasificar(replace(pub,ip_host='127.0.0.1'))` | `'intencion_loopback'` | Intención declarada: 127.0.0.1 |
| `p.clasificar(replace(pub,ip_host='0.0.0.0'))` | `'intencion_todas_interfaces'` | Intención declarada: 0.0.0.0 |
| `p.clasificar(replace(pub,ip_host='192.0.2.10'))` | `'intencion_interfaz_especifica'` | Intención declarada: 192.0.2.10 |
| `p.clasificar(replace(pub,ip_host='::1'))` | `'intencion_loopback'` | Intención declarada: ::1 |
| `p.clasificar(replace(pub,ip_host='::'))` | `'intencion_todas_interfaces'` | Intención declarada: :: |
| `p.clasificar(replace(pub,ip_host=None))` | `'bind_default_indeterminado'` | Intención declarada: None |
| `p.clasificar(replace(pub,puerto_host=None))` | `'publicacion_no_confirmada'` | Puerto no confirmado |
| `p.clasificar(replace(pub,modo='routed'))` | `'modo_fuera_del_modelo'` | Fuera del modelo NAT |
| `p.solapamiento(pub,replace(pub,protocolo='udp'))` | `'no'` | Protocolos diferentes |
| `p.solapamiento(pub,replace(pub,host='H2'))` | `'no'` | Hosts diferentes |
| `p.solapamiento(pub,replace(pub,ip_host='0.0.0.0'))` | `'posible'` | Colisión potencial |
| `p.solapamiento(pub,replace(pub,ip_host='::'))` | `'indeterminado'` | Familia distinta; no inferir |
| `sv.demo()` | `['activacion_posible_revisar', 'escucha_observada', 'sin_escucha_observada_en_snapshot']` | Tres estados de unidades ficticias |
| `sv.interpretar(sv.Servicio('A',True,True,None,None,None))` | `'indeterminado'` | Campos desconocidos |

## Cloud y composición

| Expresión | Resultado verificado | Lectura |
|---|---|---|
| `cl.sg(rules,'gestion','tcp',22).value` | `'permite'` | Perfil simbólico gestion, tcp |
| `cl.sg(rules,'gestion','udp',22).value` | `'deniega'` | Perfil simbólico gestion, udp |
| `cl.sg(rules,'app','tcp',22).value` | `'deniega'` | Perfil simbólico app, tcp |
| `cl.sg(rules,'app','udp',22).value` | `'deniega'` | Perfil simbólico app, udp |
| `cl.sg(rules,'datos','tcp',22).value` | `'deniega'` | Perfil simbólico datos, tcp |
| `cl.sg(rules,'datos','udp',22).value` | `'deniega'` | Perfil simbólico datos, udp |
| `cl.sg(rules,'publica-sim','tcp',22).value` | `'deniega'` | Perfil simbólico publica-sim, tcp |
| `cl.sg(rules,'publica-sim','udp',22).value` | `'deniega'` | Perfil simbólico publica-sim, udp |
| `cl.sg([], 'gestion','tcp',22,False).value` | `'desconocido'` | Reglas incompletas |
| `cl.sg([], 'gestion','tcp',22,True).value` | `'deniega'` | Conjunto completo vacío |
| `cl.acl(rules,'gestion','tcp',22,False).value` | `'desconocido'` | ACL incompleta |
| `ca.alcance_l4(cap)[0].value` | `'permite'` | Capas conocidas permiten |
| `ca.alcance_l4(cap[:-1])[0].value` | `'desconocido'` | Capa faltante |
| `ca.alcance_l4([replace(x,vigente=False) for x in cap])[0].value` | `'desconocido'` | Evidencia vencida |
| `ca.evaluar(cap,ca.Estado.DENIEGA)['aplicacion']` | `'deniega'` | Aplicación deniega |
| `ca.evaluar(cap,ca.Estado.DENIEGA)['l4']` | `'permite'` | L4 separado |
| `ca.evaluar(cap,ca.Estado.DESCONOCIDO)['aplicacion']` | `'desconocido'` | No inferir autorización |

**74 expresiones evaluadas.**
