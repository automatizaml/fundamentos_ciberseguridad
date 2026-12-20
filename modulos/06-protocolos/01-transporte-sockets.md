# 6.1 — Transporte, puertos y sockets: del proceso al paquete

[Índice](README.md) · [Siguiente](02-tcp-estructura-estados.md)

**Objetivos:** relacionar sockets y procesos con transporte e IP; distinguir un listener de una conexión; interpretar la exposición real de un servicio y las restricciones de un espacio de red.

## 1. La pieza que faltaba en el módulo 05

Una dirección IP identifica un extremo en una red IP, no una aplicación. En una misma VM pueden estar ejecutándose Nginx, un backend Python, PostgreSQL y un agente de monitorización. Cada uno necesita intercambiar datos sin recibir indiscriminadamente los de los demás. Los protocolos de transporte multiplexan y desmultiplexan esos intercambios. TCP y UDP utilizan números de puerto de 16 bits; se distinguen además por el número de protocolo de IP (TCP 6, UDP 17). Un puerto 443/TCP y 443/UDP pueden coexistir en la misma dirección, pues son espacios separados.

Un puerto es un valor en una cabecera y un atributo del extremo de transporte; no es una abertura física ni una autorización. IANA registra asignaciones de servicios, pero una aplicación puede usar otro puerto. 80/TCP suele servir HTTP; que exista conexión en él no acredita HTTP. 443/TCP suele servir HTTPS (HTTP/1.1 o HTTP/2 sobre TLS); 443/UDP suele corresponder a QUIC/HTTP/3 cuando se ofrece. Los puertos de 0 a 65535 son representables; 0 se reserva normalmente en el protocolo y en una llamada bind suele solicitar al SO que elija un puerto disponible. IANA clasifica 0–1023, 1024–49151 y 49152–65535 como system, user y dynamic/private; los rangos efímeros efectivos del SO pueden diferir. No inferir roles a partir de un número alto.

```mermaid
flowchart LR
    A["Cliente: proceso"] --> B["Socket IP y puerto local"]
    B --> C["TCP o UDP"]
    C --> D["IP origen/destino"]
    D --> E["Enlace y ruta"]
    E --> F["IP destino + protocolo + puerto"]
    F --> G["Socket receptor"]
    G --> H["Proceso servidor"]
```

## 2. Identificación de un flujo

En un contexto de red dado (namespace, VRF u otros), una conexión TCP suele distinguirse por la 4-tupla de direcciones/puertos locales y remotos; añadir protocolo forma la 5-tupla usada por muchos dispositivos y observadores. Ejemplo estrictamente documental: TCP 192.0.2.10:53000 → 192.0.2.20:443. Dos clientes pueden conectarse al mismo listener del servidor porque difiere su extremo remoto. Un dispositivo NAT puede cambiar las tuplas observadas en cada lado; una conexión QUIC puede sobrevivir a ciertos cambios de dirección mediante identificadores de conexión, como se estudiará en 6.10. No usar 5-tupla como identificador universal de sesión de usuario.

En Linux los namespaces separan tablas de rutas, interfaces y sockets. Un puerto en un contenedor puede estar escuchando sin publicarse en el host, y el host puede redirigir a un contenedor mediante mecanismos que dependen de su motor y configuración. Una dirección 127.0.0.1 pertenece al namespace correspondiente. El backend que escucha únicamente en loopback de su contenedor no se vuelve alcanzable desde otro por definir un nombre DNS. En un sistema multiusuario también importan permisos, capacidades, políticas y firewall.

| Objeto | ¿Qué contiene? | ¿Qué NO demuestra? |
|---|---|---|
| Listener TCP | Extremo local y cola de solicitudes | Acceso desde Internet |
| Socket TCP conectado | Extremos local/remoto y estado | Autorización sobre datos |
| Socket UDP ligado | Dirección/puerto local | Una sesión TCP establecida |
| Regla de firewall | Condiciones y decisión | Que exista proceso escuchando |
| Socket visible en host | Evidencia temporal desde ese namespace | Que la vista de todo contenedor sea igual |
| DNS | Resolución nombre→datos, por ejemplo dirección | Que se pueda conectar o que un usuario sea legítimo |

## 3. API de sockets: secuencia de llamadas

Servidor TCP: socket(AF_INET, SOCK_STREAM) crea descriptor; bind fija dirección local; listen prepara aceptación; accept devuelve **otro** socket para el par conectado. El listener permanece separado. Cliente: socket y connect; el SO selecciona extremo local si no se ligó. send/sendall y recv manejan bytes. send puede devolver menos bytes de los solicitados; sendall intenta enviarlos todos o falla, y su retorno correcto no certifica que aplicación remota los haya procesado. recv(n) devuelve hasta n bytes, no necesariamente exactamente n. Un recv vacío en TCP indica EOF para lectura ordinaria (si se pidió tamaño positivo). shutdown(SHUT_WR) cierra el sentido de envío, mientras el otro puede seguir vivo. close libera el descriptor; cierre protocolario depende de estado y OS.

UDP: socket(AF_INET, SOCK_DGRAM), bind, sendto y recvfrom. bind no inicia sesión; connect en UDP puede fijar el destino por defecto y filtros de recepción, sin handshake TCP. Un datagrama vacío es posible y no equivale al EOF de TCP. recvfrom con búfer insuficiente puede truncar datagrama y descartar resto; comportamiento/API de aviso depende del SO. Para aprendizaje usaremos payloads pequeños y límites explícitos.

## 4. Direcciones de escucha y alcance

| Bind (conceptual) | Alcance local |
|---|---|
| 127.0.0.1 | Loopback IPv4 del namespace |
| 192.0.2.20 (ficticia) | Una dirección asignada específicamente |
| 0.0.0.0 | Todas las direcciones IPv4 locales aplicables |
| ::1 | Loopback IPv6 |
| :: | Wildcard IPv6; dual stack depende de IPV6_V6ONLY/SO |

No confundir 0.0.0.0 con una dirección de destino normal. No uses comodines para el laboratorio. Una escucha en wildcard puede ser necesaria en una arquitectura real, pero exige revisar publicación, ACL, firewall, TLS, segregación y autenticación. No cambies bind para resolver un problema sin entender esos efectos. En este curso los servidores de práctica se ligan únicamente a 127.0.0.1 y puerto 0 (efímero propio).

## 5. Timeout, bloqueo, capacidad y diagnóstico

Un socket bloqueante espera disponibilidad, datos o error. Timeout limita espera de determinadas operaciones; repetir lecturas con timeout no necesariamente impone un plazo total. Una aplicación real requiere presupuesto global de tiempo, límites de mensajes, conexiones y concurrencia, cancelación, colas controladas, métricas e idempotencia cuando proceda. No usar un retry ilimitado ante todos los fallos. 
- Connection refused: normalmente rechazo local/remoto, por ejemplo ausencia de escucha o rechazo; no prueba por sí mismo cuál dispositivo rechazó.
- Timeout: puede haber pérdida, filtrado, ruta, saturación o servidor lento; identifica fase.
- Reset: una conexión se abortó mediante RST o error reportado; no presupone ataque.
- EOF: el otro extremo terminó el envío; el mensaje de aplicación podría estar incompleto.
- Respuesta HTTP 503: transporte y protocolo de aplicación funcionaron lo suficiente para recibir una respuesta; diagnostica dependencia/servicio, no confundir con TCP.

En servidor real distingue bind interno, conexión upstream, TLS, host HTTP y autorización. Imagina una aplicación RAG: obtener respuesta TCP del puerto de la API no significa que el motor de recuperación, embeddings, base vectorial o base de datos estén sanos; /health liveness y /ready readiness deben tener objetivos diferentes, sin exponer secretos.

**Práctica:** [06-B](laboratorios/06B-tcp-local.md), [06-C](laboratorios/06C-udp.md) y anexo A. **Fuentes:** R57, R58, R71, R72.
