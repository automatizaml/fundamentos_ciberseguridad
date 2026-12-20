# 7.7 — CGNAT, doble NAT, IPv6 y redes de proveedores

[Índice](README.md) · [Anterior](06-dnat-y-publicacion.md) · [Siguiente](08-icmp.md)

**Objetivos:** entender por qué una publicación local puede no estar disponible desde Internet, separar CGNAT de IP privada, y reconocer diferencias IPv6 y NAT de transición; relacionar con VPS y conectividad residencial.

## 1. NAT en más de un nivel

NAT en router de hogar transforma red privada hacia dirección WAN; el ISP puede aplicar otra traducción de muchos abonados a IPs públicas (CGN, Carrier-Grade NAT). El bloque 100.64.0.0/10 está reservado como Shared Address Space (RFC6598), es decir 100.64.0.0 a 100.127.255.255. No es bloque RFC1918 ni espacio globalmente enrutable de Internet. Algunas redes internas/overlays también usan direcciones compartidas o privadas; encontrar 100.64.x no acredita por sí solo CGN del ISP: confirmar topología, dirección WAN de equipo autorizado y contrato/proveedor. En un doble NAT, router interior puede publicar a su lado WAN, pero un gateway adicional necesita mapeo/política correspondiente. Si usuario carece control sobre CGN, publicación entrante ordinaria usualmente no puede configurarla solo con router doméstico.

```mermaid
flowchart LR
 A["Equipo 10.7.1.10"] --> H["Router hogar"]
 H -->|"WAN compartida 100.64.x"| C["CGN del proveedor"]
 C -->|"IP externa compartida"| S["Servicio externo"]
```

Usar salida autorizada a servicio SaaS puede funcionar porque traducción crea mapeo de salida; solicitud desde Internet hacia IP compartida no conoce abonado/puerto sin estado/mapeo de proveedor. No buscar rutas de evasión de políticas de tercero. Soluciones legítimas según necesidad/proveedor: solicitar IP pública/disponibilidad IPv6, usar VPS bajo control propio y canal de administración autorizado, o VPN corporativa/overlay autorizado (módulo 08). Las alternativas requieren control de identidad, confianza, cifrado, red de gestión y límites, no publicar escritorio remoto/DB por conveniencia. No asumir "IP dinámica" = CGN: una IP pública dinámica puede aceptar entradas según contrato y firewall, y una privada estática no. Dynamic DNS cambia resolución, no crea ruta/DNAT ni atraviesa CGN.

## 2. Direcciones de distinto tipo

| Bloque | Uso principal |
|---|---|
| 10/8, 172.16/12, 192.168/16 | Privadas IPv4 (RFC1918) |
| 100.64/10 | Shared Address Space (RFC6598) |
| 127/8 | Loopback IPv4 |
| 169.254/16 | Link-local IPv4 |
| 192.0.2/24, 198.51.100/24, 203.0.113/24 | Documentación IPv4 |
| ::1/128 | Loopback IPv6 |
| fe80::/10 | Link-local IPv6, requiere contexto de enlace |
| fc00::/7 (uso común fd00::/8) | ULA IPv6 según RFC4193 |
| 2001:db8::/32 | Documentación IPv6 |
| IPv6 global unicast | Puede ser enrutable según asignación/política, no implica permiso |

No usar clasificación simplista por primera cifra, ni API `is_private` de Python como ACL: pueden cambiar interpretación de “no global” según versión y registros; shared puede no clasificarse igual que privadas RFC1918. Para política de red usar prefijos explícitos, inventario y fuente de registros IANA. IPv6 puede coexistir con IPv4; una app con public IP v6 y IPv4 tras CGN puede ser accesible por v6 si política permite. No asumir NAT protege v6.

## 3. IPv6: routing sin NAT como requisito

El espacio IPv6 posibilita direccionamiento extremo a extremo y delegación de prefijos; IPv6 no requiere NAT44 para conservación de direcciones. Direcciones globales pueden estar asignadas a hosts; firewall/ACL sigue siendo esencial para restringir entrada. Hosts usan link-local, ULA/globales, selección de origen, RA/ND y rutas (módulos 05/06). Una interfaz con global IPv6 no demuestra ruta default, publicación DNS AAAA, firewall ni aplicación escuchando IPv6. Bind 0.0.0.0 es IPv4; bind :: dual-stack depende de OS/opciones. Pruebas separadas A/AAAA y escucha/política son importantes. No desactivar IPv6 sin analizar dependencias y política; tratar ambas familias.

IPv6 usa Hop Limit, no checksum header base y routers no fragmentan paquetes de tránsito; PMTUD crítico. ICMPv6 no es simplemente “ping”: ND, RA, Packet Too Big, errores son fundamentales. Bloquear todo ICMPv6 puede afectar funcionamiento básico. 

## 4. Transición entre familias

NAT64 permite traducción IPv6↔IPv4 para flujos soportados según arquitectura, con un prefijo que representa destinos IPv4. DNS64 puede sintetizar AAAA a partir de A para cliente IPv6, bajo reglas; interacción DNSSEC y nombres/literales IPv4 requiere diseño. 464XLAT usa traducción cliente/proveedor para soportar aplicaciones IPv4 sobre acceso IPv6; no es mero port forwarding IPv4. NAT46 y NPTv6 son conceptos diferentes; NPTv6 traduce prefijos IPv6 según mecanismo sin equivaler NAT44/PAT stateful, no se requiere en toda red. No implementar traducciones entre familias en código didáctico; NAT modelo es v4 solamente.

## 5. Caso VPS + contenedores + hogar

Usuario opera VPS en proveedor con IP externa asignada o gateway de cloud. App en contenedor se liga a IP privada/bridge; publicación del host o load balancer define alcance. Desde hogar con CGN, cliente inicia TLS al VPS, no requiere abrir puerto en hogar. Si administración del hogar requiere acceso remoto, evaluar opciones legítimas con autorización y MFA, sin exponer servicios internos. Verificar:
- De quién es IP y quién controla cada NAT/firewall.
- Qué direcciones son locales, cuáles se anuncian por DNS y qué familia elige cliente.
- Qué flujo de ida/retorno se espera y dónde hay estado/traducción.
- Qué políticas de proveedor, router, host, contenedor y aplicación restringen.
- ¿Cambios de IP/DNS, MTU de túnel y failover afectan continuidad?
No consultar IP externa de usuario mediante servicios de terceros por defecto. Usar consola/proveedor autorizado, documentación y verificación futura bajo alcance; este módulo no inspecciona routers reales ni realiza conexión exterior. 

**Práctica:** [07-G](laboratorios/07G-arquitectura.md). **Fuentes:** R48, R49, R84, R85, R93.
