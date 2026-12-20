# 7.12 — VPS, Docker, servicios privados y diagnóstico integrado

[Índice](README.md) · [Anterior](11-pcap-rutas.md)

**Objetivos:** representar SaaS con rutas y límites de confianza, diagnosticar 502/504 y accesos sin publicar datos ni debilitar controles.

## 1. Arquitectura ficticia SAD

SAD ofrece portal documental, firma y RAG con frontend web, API, PostgreSQL, vector store y tareas. VPS/proveedor con red ingreso, app, datos, gestión y backups. IP privadas/subredes de ejemplo y borde documental. No desplegar ni copiar reglas.

```mermaid
flowchart LR
 CL["Clientes"] -->|"TLS HTTPS"| G["Gateway / LB"]
 G -->|"Publicación prevista"| P["Reverse proxy"]
 P -->|"Canal interno"| APP["API / contenedor app"]
 APP --> DB["DB red datos"]
 APP --> RAG["Motor RAG privado"]
 ADMIN["Gestión autorizada"] -->|"Canal separado"| P
 ADMIN --> APP
 DB --> BK["Backups controlados"]
```

| Segmento | Prefijo hipotético | Rol |
|---|---|---|
| gestión | 10.7.0.0/24 | Operadores, monitorización |
| ingreso | 10.7.1.0/24 | Proxy/edge |
| app | 10.7.2.0/24 | API/tareas |
| datos | 10.7.3.0/24 | DB/vector |
| backup | 10.7.4.0/24 | Respaldo |
| borde | 192.0.2.0/24 | Documentación |

Pueden ser routers/bridges/VRF o redes gestionadas. Segmentos no se vuelven aislados por subnet: rutas y controles separados, dirección/estado/política, identidades y egress. NAT de salida no autoriza Internet. Proxy no debe exponer backend ni confiar headers del cliente sin control. DB no debería publicarse exterior. Autorización tenant/recurso (módulo20) y RLS (18) complementan.

| Origen→destino | Puerto referencia | Motivo | Evidencia |
|---|---|---|---|
| Cliente→proxy | TCP443 o UDP443 según h3 | Portal TLS | endpoint, policy, cert, app |
| Proxy→API | TCP interno contrato | HTTP upstream | ruta, bind, identidad |
| API→DB | TCP5432 interno | datos | regla específica, DB auth/RLS |
| API→RAG | TCP específico interno | recuperación | identidad, scope |
| Gestión→servicio | canal admin autorizado | mantención | MFA, permisos, auditoría |
| DB→backup | canal específico | respaldo | cifrado, integridad |
| Cliente→DB directo | no permitido | no justificado | prueba negativa futura propia |

No hay reglas ejecutables ni apertura. En contenedores, IP/prefijos pueden cambiar al recrear; usar resolución de servicio interna según contrato. Docker network inspect puede revelar endpoints; solo red propia autorizada, salida mínima. Acceso a daemon es sensible; nunca elevar privilegios o extraer secretos/env para observar.

## 2. Caso proxy 502

DNS/TLS a proxy funcionan, 502. App recreada, upstream referencia IP obsoleta; resolver distinto; app ligada loopback de contenedor; política o TLS interno. 502 prueba mensaje de gateway, no backend procesado. Verifica proxy→API por contexto, ruta, nombre, listener app, firewall y upstream TLS. Correlaciona logs con request ID mínimo; no publicar puerto API. Loopback puede servir entre procesos del mismo contexto, no otro namespace. No cambiar wildcard a ciegas.

## 3. VPN y solapamiento

Una ruta overlay a 10.7.3/24 se solapa con red física 10.7/16. Contexto policy puede elegir distinto. DB pensada para app, no acceso gestión salvo política. Verifica namespace, source, familia, tabla, LPM, solapamiento y next hop. No tocar VPN, rutas ni abrir DB. Autorización recurso/DB sigue independiente; si vía de gestión legítima es consola API no usar DB innecesariamente.

## 4. Carga PDF se detiene

Tras cambio proveedor/túnel, GET pequeño responde, PDF espera. Hipótesis MTU reducida/ICMP error no vuelve, límite HTTP413, 504, almacenamiento lento, pool agotado. Obtén tiempos por fase y logs; MTU/overhead previstos, futuro laboratorio acotado propio para señales ICMP PTB. No concluir blackhole solo por tamaño. Para POST firma, no retry ciego; podría persistir pese a timeout, consultar estado transaccional e idempotencia. No desactivar DF ni ICMP, cambiar MTU global sin validación.

## 5. Publicación interna sí, externa no

Cliente local usa split DNS a IP privada, no cruza DNAT; otro intenta exterior/AAAA y falla. Hipótesis CGN, regla incompleta, protocolo distinto, firewall proveedor/host, puerto escucha o retorno. Comprueba DNS esperado y contrato IP WAN de proveedor autorizado, diseño NAT/política, familia. Dibuja tuplas ida/retorno; hairpin no prueba exterior. No abrir panel/DB para prueba. No consultar resolutores externos en módulo.

## 6. Evidencia mínima

| Campo | Ejemplo ficticio |
|---|---|
| Alcance | SAD-lab, no producción |
| Síntoma | 502 proxy |
| Contexto | namespace proxy (modelo), IPv4 |
| Par | proxy→api:8000 |
| Routing | /24 esperado, tabla app |
| Estado | ruta prevista sí, TCP falla modelo |
| Fecha | ISO8601 UTC |
| Hipótesis | bind, retorno, DNS interno, política |
| Próxima evidencia | logs correlacionados y listener |
| Límite | no causa definitiva ni red real |
| Cambio/rollback | plan tras validación autorizada aislada |

Minimiza datos: no subir RUT/cabeceras/documentos/credenciales/topología real. Mantener versiones, datos sintéticos, distinguir test ejecutado de inferencia. Siguiente unidad: firewalls, VPN, proxies, segmentación y Zero Trust. Comprender routing/NAT evita resolver problemas debilitando controles.

**Práctica:** [07-G](laboratorios/07G-arquitectura.md), [07-K](laboratorios/07K-diagnostico.md). **Fuentes:** R77–R93, R69–R75.
