# 05. Inventario de sockets: kernel Linux, TCP, UDP y ss

## Objetivos

Observar socket propio, asociar descriptor/inode, interpretar estados y contrastar interfaces del kernel. No se descubren otros puertos, hacen conexiones, escaneo, captura ni se envían paquetes.

## 1. De descriptor a objeto de kernel

socket obtiene un descriptor que referencia objeto del kernel; bind fija endpoint. TCP listen pone socket en escucha con cola; accept devolvería socket conectado por conexión atendida. No se ejecuta accept ni connect: creamos listener efímero sin clientes. UDP bind fija endpoint sin listen, no usa estado LISTEN TCP. Ninguna operación prueba accesibilidad desde red.

Linux representa descriptores propios en /proc/self/fd; fstat(fd) obtiene inode. /proc/self/net/tcp y udp presentan información del **namespace de red**, no exclusivamente del PID self. Es incorrecto afirmar que listado de /proc/self/net/tcp solo muestra sockets propios. El código toma inode del socket recién creado y filtra en memoria fila correspondiente antes de decodificar/retornar. No imprime tabla, números de puerto/inode ni direcciones ajenas. Linux documenta proc/net/tcp como interfaz obsoleta frente a tcp_diag; se usa didácticamente para representar bytes y se contrasta con ss.

## 2. Representación hexadecimal

En formato IPv4 Linux little-endian, 127.0.0.1 suele aparecer 0100007F; puerto decimal 8080 aparece 1F90. Ajustar orden de bytes para dirección, no invertir indiscriminadamente campos. Puerto se interpreta entero hex; estado 0A es LISTEN TCP. Para UDP ligado sin conexión se observó 07 (representación del kernel), no LISTEN TCP.

El parser fila_propia() separa columnas, compara inode y exige exactamente una fila. Omite otras antes de interpretar direcciones y rechaza formato inesperado. Usa sys.byteorder para IPv4 Linux; no parsea TCP6/UDP6, cuya representación exige tratamiento distinto. Si no aparece, error/indeterminado de instrumentación; no «puerto cerrado».

## 3. Contraste con ss

ss consulta estadísticas y estados. Opciones -l, -n y familia/protocolo distinguen escucha/sockets ligados y números sin resolución de nombres. La práctica ejecuta ss con filtro al puerto efímero propio y 127.0.0.1, sin parámetros externos. No enumera otros endpoints. Si falta ss, None indica no verificado por esa fuente; no sustituir otro destino. iproute2 6.15.0 comprobado.

```mermaid
flowchart LR
 A[Socket propio Python] --> B[bind loopback puerto 0]
 B --> C[getsockname y fstat]
 C --> D[proc: filtro inode propio]
 C --> E[ss: filtro IP y puerto propios]
 D --> F[Comparación booleana]
 E --> F
```

[socket_local.py](codigo/socket_local.py) no transmite tráfico ni conecta. TCP listen(1) habilita cola; cierre por context manager. Loopback aún accesible a otros procesos del mismo namespace; ejecutar VM propia aislada. No autentica procesos locales. No usar wildcard real. Resultado tcp loopback=True, coincide=True, acepta=True, kernel=0A, ss_coincide=True; UDP loopback=True, coincide=True, acepta=False, kernel=07, ss_coincide=True. SO_ACCEPTCONN distingue escucha TCP del socket UDP ligado.

## 4. Interpretación profesional

- Instancia activa pero no aparece socket: examinar namespace, socket activation, Unix socket y permisos de observador. No afirmar inexistencia.
- ss vs configuración discordante: verificar mismo proceso, namespace, build y fecha.
- Listener no demuestra saludo HTTP, cifrado, acceso ni autorización.
- Proxy puede exponer ruta lógica sin publicación directa del backend.
- Regla firewall no es visibilidad de listener: evidencia independiente.
- Socket efímero cliente no servicio permanente; diferenciar dirección local/remota y estado.

Windows Get-NetTCPConnection/Get-NetUDPEndpoint y macOS herramientas de sockets tienen semántica distinta; consultas de referencia limitadas a fixture propio, no ejecutadas. En producción se requiere autorización y protección de salidas. No publicar tablas de sockets del host.

**Práctica:** [Laboratorio D](laboratorios/D-sockets.md). Ejecuta script y tests del parser con fila ajena malformada y ausencia de inode. **Fuentes:** R210, R211, R213. [Siguiente](06-servicios.md).
