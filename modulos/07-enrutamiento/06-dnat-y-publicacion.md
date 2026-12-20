# 7.6 — DNAT, redirección de puertos, hairpin y publicación de servicios

[Índice](README.md) · [Anterior](05-nat-fundamentos.md) · [Siguiente](07-cgnat-ipv6.md)

**Objetivos:** interpretar publicación de servicio de punta a punta, distinguir DNAT de reverse proxy y controles; seguir el retorno y plantear arquitectura de publicación segura sin crear reglas ni exponer puertos.

## 1. Publicar no es escuchar

Un servicio en un servidor puede escuchar 10.7.2.20:8443 (ficticio). Un gateway tiene IP externa 192.0.2.5 y presenta 443/TCP. DNAT puede traducir destino 192.0.2.5:443 a 10.7.2.20:8443. El servidor necesita camino de respuesta coherente (a través del traductor, o diseño equivalente), y la traducción inversa debe hacer que cliente observe respuesta desde el endpoint esperado original. El gateway también necesita forwarding, ruta al backend, vecinos, política y recursos. Que DNS resuelva nombre a gateway no demuestra que exista DNAT ni escucha. 

```mermaid
sequenceDiagram
 participant C as Cliente 198.51.100.10
 participant G as Gateway 192.0.2.5
 participant A as Backend 10.7.2.20
 C->>G: TCP dst 192.0.2.5:443
 G->>A: destino traducido 10.7.2.20:8443
 A-->>G: respuesta (según ruta retorno)
 G-->>C: origen traducido 192.0.2.5:443
```

El origen puede conservarse en DNAT simple o sufrir SNAT de acuerdo con diseño. En el modelo 07-F, original TCP 198.51.100.10:51000→192.0.2.5:443; traducción destino a 10.7.2.20:8443. Una política ficticia permite origen de 198.51.100.0/24 y deniega 203.0.113.10. Sin publicación 5432. El modelo separa coincidencia de traducción de decisión. No implementa NAT de retorno ni inspección del paquete; el usuario deduce tabla simétrica conceptual. No es configuración ejecutable.

| Concepto | Qué modifica | Qué podría observar el backend |
|---|---|---|
| DNAT | IP/puerto destino | IP original cliente (si no SNAT) y puerto interno |
| SNAT | IP/puerto origen | IP traducida gateway |
| Port mapping con proxy de usuario | Nuevo socket/flujo según implementación | Proxy como peer, no necesariamente cliente |
| Reverse proxy HTTP | Termina sesión/transporte según modo y reenvía solicitudes | IP peer proxy, headers solo bajo confianza |
| Load balancer L4 | Distribuye flows (NAT/proxy/DSR según diseño) | Depende de método y preservación de origen |

DNAT puede ser transparente para protocolo de aplicación que no usa IP incrustada; reverse proxy HTTP puede seleccionar host/path, terminar TLS, políticas de identidad/caché/rate limits y cabeceras. No equipararlos. TLS puede terminar en backend, proxy o balanceador según diseño, y cada salto puede tener requisitos de cifrado distintos. No instalar server demo abierto.

## 2. Puertos por protocolo, interfaz y alcance

El número de puerto es 16 bits por protocolo. 443/TCP y 443/UDP espacios distintos; publicar TCP no publica UDP. HTTP/3 usa QUIC sobre UDP en casos usuales (módulo 06). Bind wildcard en app puede escuchar todos los IP pertinentes del namespace, pero no implica automáticamente exposición exterior; en un contenedor, bridge/host/routed/overlay y firewall del motor afectan. Por otro lado publicar puerta del host puede exponer en varias interfaces incluso si app parece “interna”. Verifica qué IP se publica, protocolo, puerto, interfaz, reglas del proveedor y firewall local/contenedor, no solo docker ps. 

Docker Engine publicación de puertos (en bridge típico) crea mecanismos según plataforma/firewall y en algunos casos proxy; host port y container port pueden diferir. EXPOSE en Dockerfile es metadato/documentación; no publica puerto por sí solo. Compose `ports` mapea según sintaxis y modalidad; `expose` documenta puertos internos y no es promisoria ACL. Servicios de la red de contenedores pueden comunicarse según configuración y políticas, no confundir evitar publicación con comprobar aislamiento. Docker advierte que publicación suele exponer a direcciones de host por defecto; bind explícito loopback reduce exposición prevista pero verificar versión, modo de red/routing y políticas aplicadas (en versiones anteriores hubo matices de acceso L2). En este curso no desplegamos port mapping, inspeccionamos documentación o modelo. 

Inventario de exposición antes de aprobar flujo:
| Servicio ficticio | Namespace/rol | Puerto | Destinatario previsto | Justificación |
|---|---|---|---|---|
| Proxy HTTPS | borde | TCP 443 | Clientes autorizados/Internet según servicio | Entrada autenticada |
| Backend API | red app | TCP 8000 | Proxy | No publicación directa |
| DB PostgreSQL | red datos | TCP 5432 | App autorizada | Credenciales mínimas, RLS |
| Redis | red datos | TCP 6379 | App autorizada | Sin exposición pública |
| Panel gestión | red admin | puerto según servicio | Operadores autorizados | VPN/identidad |

Es tabla de diseño, no receta firewall. No escanear redes para probar este inventario; contrastar configuración y observación local de socket propio.

## 3. Hairpin NAT y split DNS

Hairpin/loopback NAT: cliente interno intenta acceder al servicio con IP externa publicada en mismo traductor. Si traduce destino a backend interno pero preserva origen interno, backend podría responder directamente por LAN al cliente; este espera respuesta desde IP externa/puerto original, no from backend, por lo que puede fallar. Una solución arquitectónica puede necesitar SNAT adicional para retorno vía NAT, o DNS interno (split-horizon) que resuelve nombre a destino interno controlado, o reverse proxy interno. La elección afecta visibilidad de IP, TLS/nombre y políticas, no siempre hay soporte hairpin. No usar hairpin como bypass de controles; validar certificados/nombre, logs y separación de tráfico. Sin acceso externo asegurado, prueba interna no prueba publicación desde Internet; y acceso interno por nombre privado no valida DNS público.

## 4. Flujo de entrada y salida en Linux: concepto netfilter

Netfilter expone hooks para procesamiento de paquetes. De forma simplificada para rutas entrantes: PREROUTING (antes de decisión de ruta), luego INPUT si local o FORWARD si tránsito, POSTROUTING en salida según camino. Tráfico local utiliza OUTPUT, luego POSTROUTING. DNAT de tráfico entrante normalmente antes de decisión de ruta (destino cambiado puede ser backend), SNAT en salida después de decisión; existen otros escenarios y prioridades, implementaciones nftables/iptables y backends diversos. Conntrack asociará ida/retorno, la evaluación de NAT de flujo no es idéntica a evaluación de cada paquete por filter. No asumir que reglas inspectan siempre tupla original; hook y orden determinan qué valores. Docker, cloud y firewalls pueden agregar sus propias reglas. Para nftables `nft list ruleset` es consulta sensible de permisos; no ejecutar si no se autoriza y nunca subir reglas reales. El detalle práctico firewall se trabaja en módulo 08.

```mermaid
flowchart LR
 I["Entrada"] --> PRE["PREROUTING posible DNAT"]
 PRE --> R{"Ruta"}
 R -->|Local| IN["INPUT → proceso local"]
 R -->|Tránsito| FW["FORWARD / política"]
 OUT["Proceso local → OUTPUT"] --> POST["POSTROUTING posible SNAT"]
 FW --> POST
 POST --> E["Interfaz salida"]
```

Flujo de control conceptual, no representación completa de hooks/orden de cadenas, offload o filtros de puente. Un filtro en INPUT no controla necesariamente tránsito FORWARD. Publicación no se valida añadiendo reglas amplias en INPUT/FORWARD. Cambio de Docker/firewall puede alterar accesibilidad; revisar titular y rollback.

## 5. Riesgos y evidencia

Un error de exposición de DB, panel admin, servicio de desarrollo o broker puede permitir accesos no previstos; no basta puerto “no estándar” para proteger. No usar escaneos ni tráfico de terceros. Evidencia en laboratorio: inventario declarado, tupla solicitada, regla que traduce, decisión de política, servicio que debería escuchar, ruta de retorno y responsable; pruebas negativas (origen no aprobado, protocolo distinto, puerto no publicado) en modelo. La ausencia de publicación no demuestra servicio inaccesible por otras rutas; requiere análisis de todas fronteras y controles.

**Práctica:** [07-F](laboratorios/07F-dnat.md). **Fuentes:** R82–R84, R90–R92.
