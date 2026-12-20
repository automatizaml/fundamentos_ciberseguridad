# 6.5 — DNS: arquitectura distribuida, zonas y resolución

[Índice](README.md) · [Anterior](04-udp.md) · [Siguiente](06-dns-wire-seguridad.md)

**Objetivos:** seguir una resolución iterativa y recursiva, distinguir zona de dominio, seleccionar registros y calcular efectos de TTL. Todos los nombres y direcciones de ejemplos son ficticios (.example y bloques de documentación), sin consultas externas.

## 1. El problema de asignar nombres

Una aplicación quiere llegar a portal.sad.example mientras la infraestructura puede mover IP, balancear tráfico o tener IPv4/IPv6. DNS (Domain Name System) es una base distribuida y jerárquica de registros de recursos. No es una única tabla global ni exclusivamente nombre→IP. Puede publicar autoridades, alias, mail exchangers, delegaciones, servicios y metadatos. DNS por sí solo no selecciona ruta, puerto HTTP, certificado válido o permiso al recurso. Un nombre puede tener varias IP, una IP muchos nombres y un alias una cadena de resolución.

La jerarquía usa etiquetas (labels) separadas por puntos. El root está representado por el punto final: portal.sad.example. es nombre absoluto; sin punto final puede estar sujeto a sufijos de búsqueda según resolver. El nombre está ordenado de lo más específico a la izquierda a lo general a la derecha. Cada etiqueta DNS tradicional admite hasta 63 octetos y la representación wire completa hasta 255 incluidas longitudes y terminador; nombre visible puede tener menos. IDNA permite representar nombres internacionalizados en ASCII según reglas; no equivaler Unicode visual a identidad, y evitar comparar nombres solo por aspecto. .example está reservado para ejemplos. 

## 2. Dominio y zona

Dominio es un nodo y su subárbol del espacio de nombres, por ejemplo sad.example. Zona representa el conjunto administrativo de datos autoritativos servidos por un conjunto de servidores, excluyendo descendientes delegados excepto datos pertinentes de delegación/glue. Un dominio puede abarcar varias zonas. SOA indica inicio de autoridad de una zona y parámetros; NS indica servidores de nombres. Delegar sub.sad.example a otro conjunto de servidores crea límite de autoridad. El padre publica delegación; si nombre de servidor está en zona delegada, direcciones glue pueden ser necesarias para alcanzar autoridad sin ciclo. Glue no equivale a respuesta autoritativa final del hijo.

Un servidor autoritativo publica datos de zonas que administra. Un resolutor recursivo busca respuestas por cuenta del cliente, consultando autoridades y usando caché. Un stub resolver normalmente delega trabajo al recursivo. Un forwarder envía consultas a otro resolutor según política. Un mismo software puede desempeñar roles, pero conviene separarlos según exposición y seguridad. La configuración de file hosts o NSS, caché del navegador/OS, VPN y resolutores privados pueden cambiar el camino; por eso consultar DNS no reproduce necesariamente lo que aplica una biblioteca.

```mermaid
sequenceDiagram
 participant U as Stub cliente
 participant R as Resolvedor recursivo
 participant Ra as Raíz
 participant T as TLD (ejemplo conceptual)
 participant Z as Autoridad sad.example
 U->>R: Consulta A portal.sad.example.
 R->>Ra: ¿autoridad para parte del nombre?
 Ra-->>R: Referencia
 R->>T: Consulta hacia delegación
 T-->>R: Referencia a autoridad
 R->>Z: Consulta del registro
 Z-->>R: A+TTL
 R-->>U: Respuesta y caché
```

Diagrama conceptual (los nombres .example no se delegan como una zona pública real). Resolutor suele tener información previa; no realiza todos los pasos cada vez. QNAME minimization puede reducir datos enviados antes de autoridad final. Recursión: cliente espera solución final o error. Iteración: servidor entrega respuesta disponible o referencia; cliente sigue delegaciones. RD solicita recursión, RA anuncia disponibilidad, AA indica respuesta autoritativa en contexto. Ninguna bandera sola reemplaza validación DNSSEC.

## 3. Tipos de RR y semántica

Cada registro de recurso (RR) incluye nombre propietario, tipo, clase, TTL y RDATA. Registros de igual propietario, clase y tipo constituyen RRset; miembros deberían tener TTL coherente. IN es clase Internet. Ejemplos hipotéticos:

| Tipo | Código | RDATA / utilidad |
|---|---:|---|
| A | 1 | IPv4, portal.sad.example. → 192.0.2.20 |
| AAAA | 28 | IPv6, portal → 2001:db8:6::20 |
| CNAME | 5 | Nombre canónico, alias app → portal |
| NS | 2 | Nombre de autoridad, no dirección IP directa |
| SOA | 6 | Autoridad, contacto codificado, serial, timers |
| PTR | 12 | Nombre asociado a dirección vía zona inversa |
| MX | 15 | Preferencia y nombre de servidor de correo |
| TXT | 16 | Cadenas de texto, SPF/verificaciones y otros usos |
| SRV | 33 | Prioridad, peso, puerto, nombre destino |
| CAA | 257 | Política de autoridades certificadoras autorizadas |
| SVCB / HTTPS | 64 / 65 | Parámetros de servicio y alternativas, según especificación |
| DS, DNSKEY, RRSIG | 43, 48, 46 | Registros de cadena de confianza DNSSEC |
| OPT | 41 | Pseudo-RR EDNS, no dato de zona |

CNAME expresa alias, normalmente no comparte otros datos ordinarios con el mismo nombre (excepciones relacionadas con DNSSEC). En ápice de zona se requieren SOA/NS, por lo que CNAME ordinario allí no es equivalente a un registro A; productos ofrecen mecanismos propietarios de flattening/alias, verificar semántica. MX designa nombre, la preferencia más baja generalmente se prioriza; TXT no autentica automáticamente a quien respondió; PTR inverso útil para diagnóstico, no identidad. SRV no cambia puerto de una URL HTTP arbitraria: cliente debe implementar ese mecanismo. HTTPS/SVCB ayudan a descubrimiento de parámetros, no garantizan que cliente los utilice.

## 4. Caché, tiempos y cambio de infraestructura

TTL (segundos) limita cuánto debe poder conservar un dato sin nuevo contacto dentro de políticas del resolver. A t0=0 el recursivo recibe A con TTL300; a t=120, TTL restante 180; t=299 queda 1; a t=300 expira en modelo simple. Los recursivos pueden tener políticas de mínimos/máximos, prefetch o servir stale con criterios; TTL no garantiza propagación simultánea entre todos los caches del mundo. RRs diferentes, delegaciones y respuestas negativas tienen tiempos diferentes.

Al migrar un servicio de IP A a B, reducir TTL con anticipación al cambio solo beneficia a nuevas consultas después de expirar TTL antiguo, por lo que planificar coexistencia temporal, certificados y pruebas. TTL pequeño aumenta consultas a recursivo/autoridad según uso; TTL grande reduce frecuencia pero retarda cambios. No reemplaza health checks o rollbacks. Para registros negativos, NXDOMAIN significa nombre inexistente; NODATA (NOERROR sin RR solicitado y evidencia apropiada) significa que existe nombre pero no ese tipo; negative caching según SOA y reglas RFC 2308 y actualizaciones. SERVFAIL no es inexistencia, puede ser error validación, comunicación, recurso u otro problema. No confundir con timeout, ausencia de respuesta.

## 5. Ejemplo de zona y recorrido de aplicación

Fragmento **documental**, no desplegar en DNS de producción:
```dns
$ORIGIN sad.example.
$TTL 300
@ IN SOA ns1.sad.example. hostmaster.sad.example. (
  2026122001 3600 600 86400 300 )
@ IN NS ns1.sad.example.
ns1 IN A 192.0.2.53
portal IN A 192.0.2.20
portal IN AAAA 2001:db8:6::20
api IN CNAME portal
@ IN MX 10 mail.sad.example.
mail IN A 192.0.2.25
```
Un serial de SOA requiere lógica de comparación específica, no reloj universal. No se incluyó redundancia real ni DNSSEC; en producción se requiere diseño y administración autorizados. En la zona ficticia un cliente de portal resuelve A/AAAA según política; elige dirección, intenta transporte y verifica nombre en TLS; luego Host/:authority y ruta permiten selección de aplicación. CNAME no redirige navegador a otra URL, sigue nombre usado para TLS y HTTP.

Dos namespaces pueden resolver api.sad.example a direcciones distintas si se usa split-horizon. Docker u orquestador puede ofrecer DNS local para nombres de servicio. Un proceso dentro de contenedor y shell host no necesariamente consultan el mismo DNS. Revisa configuración de resolutor y familia IP en el contexto del proceso antes de modificar registros o reiniciar.

**Práctica:** [06-E](laboratorios/06E-cache.md) y [06-D](laboratorios/06D-dns-binario.md). **Fuentes:** R62–R64.
