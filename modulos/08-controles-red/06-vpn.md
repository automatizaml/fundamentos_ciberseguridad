# 8.6 — VPN: encapsulación, IPsec, WireGuard y control de acceso

[Índice](README.md) · [Anterior](05-firewalls-plataformas.md) · [Siguiente](07-proxies.md)

**Objetivos:** separar red de transporte y túnel interior, comparar protocolos, explicar cryptokey routing, rutas y filtrado posterior a descifrado. No desplegaremos túneles ni generaremos claves.

## Underlay y overlay

Una VPN puede conectar sedes (site-to-site), dispositivos de usuarios (remote access) o workloads. La red física o de proveedor transporta paquetes externos; el túnel crea una red lógica con direcciones internas. Los mecanismos criptográficos protegen el contenido entre extremos según protocolo, configuración y autenticación. Las rutas determinan si un destino va por túnel; el receptor descifra y evalúa su política interna. El servicio final todavía debe autenticar al usuario o workload.

```mermaid
flowchart LR
 A[App cliente] -->|IP interior| V1[Peer A]
 V1 -->|IP exterior / UDP protegido| U[Red transporte]
 U --> V2[Peer B]
 V2 -->|IP interior y filtro| S[Servicio]
```

Un observador de underlay puede ver IP exteriores, puertos, tamaños y tiempos. No implica anonimato. El extremo termina el túnel y puede ver datos interiores; aplicación requiere TLS si hay otros tramos no confiables. Un endpoint comprometido podría usar accesos autorizados del túnel. Evitar túnel como «red interna de confianza». Segmentación, identidad, caducidad y revocación siguen siendo necesarias.

## IPsec

RFC 4301 define arquitectura IPsec con SPD (Security Policy Database), SAD (Security Association Database) y mecanismos para seleccionar tratamiento de tráfico. SPD expresa bypass, discard o protect según política; SAD conserva parámetros de asociaciones de seguridad activas. Una SA es unidireccional; intercambio y gestión de claves suelen realizarse con IKEv2 (RFC 7296). ESP puede proporcionar confidencialidad, integridad/autenticación de origen de datos y protección anti-replay según suite y configuración; AH tiene distinto alcance y no cifra. Transport mode protege principalmente payload del IP original según protocolo; tunnel mode encapsula el paquete IP original dentro de otro.

No todas las implementaciones exponen misma forma de configuración. Las selectores de tráfico, políticas de routing, rangos solapados, NAT traversal y negociación deben concordar en ambos extremos. En NAT-T, ESP puede encapsularse en UDP según negociación relacionada; no inferir que cualquier puerto UDP abierto equivale a túnel establecido. IKE y SAs tienen tiempos de vida, renegociación y autenticación propia. Investigar quién administra identidades, certificados/claves y acceso de detrás del túnel. No diseñar criptografía propia.

## WireGuard

WireGuard usa interfaz IP virtual y asocia claves públicas de peers a prefijos permitidos; intercambia paquetes mediante UDP, autenticando/cifrando bajo diseño de protocolo. Su diseño incluye Curve25519 para ECDH, ChaCha20-Poly1305, BLAKE2s y HKDF; no implementaremos estas primitivas. Las claves privadas son secretas; las públicas identifican pares, no personas ni autorizaciones de aplicación. La elección de salida mediante AllowedIPs sigue el destino más específico; en recepción el origen interno debe corresponder al peer autenticado seleccionado para ese prefijo.

| Peer ficticio | AllowedIPs conceptuales |
|---|---|
| sede | 10.8.0.0/16, 2001:db8:8::/48 |
| gestión | 10.8.4.0/24, 2001:db8:8:4::/64 |

10.8.4.7 coincide con ambas redes; /24 gana a /16, va a gestión. Origen 10.8.4.7 atribuido al peer sede no cumple el modelo de selección. 10.8.2.7 corresponde a sede. 203.0.113.7 no tiene peer. [wg_prefijos.py](codigo/wg_prefijos.py) replica SOLO este razonamiento, rechaza duplicados exactos para evitar ambigüedad en aula. No modela configuración real, handshake, claves, cookies, rekey, rutas del SO ni endpoint. AllowedIPs de WireGuard no es sinónimo de cada ruta instalada por herramienta de gestión (wg-quick puede gestionar rutas); ni autoriza acceso a cualquier puerto de esa red.

Endpoint describe dirección exterior del peer. El dispositivo de detrás de NAT puede necesitar mantener mapeo según caso; persistent keepalive no es obligatorio para todos los peers. La última negociación y contadores ayudan a distinguir ausencia de negociación y fallo de tráfico interior, sin probar servicio final. Para inventario propio usar consultas de campos acotados (peers, allowed-ips, latest-handshakes, transfer) sin exportar claves privadas. No compartir configuraciones completas ni dumps que puedan incluir secretos.

## Split tunnel, full tunnel, overlay administrado

Split tunnel envía solo prefijos seleccionados por VPN; full tunnel dirige tráfico general de una o ambas familias por un peer/gateway, con rutas y políticas requeridas. Cada enfoque tiene tradeoffs de privacidad, capacidad/latencia, egress y riesgo de fuga DNS/IPv6. DNS puede resolverse por infraestructura distinta a la ruta IP; revisar resolución split DNS cuando proceda. Rango solapado entre hogar y oficina puede ocultar destinos. No corregir dando 0.0.0.0/0 y ::/0 a todos. Definir rutas correctas por caso y políticas de salida. Overlays administrados (p.ej. Tailscale) pueden aportar descubrimiento de peers, política de identidad y relays; no confundir administración de overlay con configuración WireGuard pura, ni acceso a red con autorización de app. OpenVPN ofrece otra arquitectura basada en TLS para control y canal de datos; la configuración y autenticación dependen de versión. No intercambiar configuraciones de protocolos.

## MTU y diagnóstico

Sobrecarga del túnel reduce tamaño IP interior; depende familia exterior/interior, UDP y protocolo, opciones, cifrado y padding. No usar una constante universal. Si underlay MTU 1500 y sobrecarga total hipotética 80 B, presupuesto IP interior 1420 B; IPv4 TCP sin opciones MSS 1380, IPv6 TCP 1360. Es cálculo, no MTU garantizada. PMTUD e ICMP necesarios, comparar con 07. Si handshake funciona pero aplicación grande falla, examinar ruta interior, política, retorno, MTU, DNS, proxy y certificados. No reducir MTU ni abrir todos los prefijos sin contexto.

**Práctica:** [08-E](laboratorios/08E-wireguard.md), [catálogo C](anexos/C-vpn.md). **Fuentes:** R102–R105, R87.
