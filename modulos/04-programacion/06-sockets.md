# 4.6 — Sockets, mensajes y encuadre

[Índice](README.md) · [Anterior](05-archivos-integridad.md) · [Siguiente](07-cli-bash-powershell.md)

**Objetivo:** comprender la diferencia entre bytes en un flujo y mensajes, validar longitudes y detectar cierre anticipado; sin escanear ni conectarse a destinos externos.

## Interfaz de comunicación

Socket es una abstracción de comunicación del SO. Puede representar una conexión TCP, un socket de datagramas o un mecanismo de comunicación local. Los tipos tienen semánticas distintas. TCP entrega un flujo fiable y ordenado de bytes mientras la conexión funciona; no conserva límites de mensajes de aplicación. El siguiente módulo desarrolla modelos de red y protocolos. Aquí usamos socket.socketpair: crea dos extremos conectados para practicar dentro del programa, sin listener público ni parámetros de destino. En Linux suele usar AF_UNIX; la implementación de Windows puede emplear mecanismos locales/loopback. No confundas el ejercicio con una simulación fiel de TCP por redes.

## Un protocolo pequeño

Si enviamos "OK" y luego "ERROR", el receptor no necesariamente obtiene cada mensaje en una llamada recv. Puede recibir parte de uno, uno completo o varios contiguos según flujo y cantidades solicitadas. Necesitamos un acuerdo: dos bytes de longitud sin signo, orden de red big endian, luego exactamente esa cantidad de bytes UTF-8. El límite didáctico por carga útil es 128 bytes y no se admiten mensajes vacíos.

```text
+----------------------+--------------------+
| longitud (2 bytes)   | carga útil (n)     |
+----------------------+--------------------+
```

Para "á": UTF-8 c3 a1, dos bytes, cabecera 00 02. Por eso se mide la carga codificada, no caracteres. struct.Struct("!H") define 16 bits en orden de red.

```python
import struct
datos = "á".encode("utf-8")
frame = struct.pack("!H", len(datos)) + datos
assert frame.hex() == "0002c3a1"
```

## Leer exactamente n bytes

recv(n) solicita hasta n bytes, no garantiza recibir n. El código exactos repite hasta completar, usa un bytearray y calcula lo faltante. Si recibe b"" antes de completar, el otro extremo ha cerrado su flujo de envío: no significa mensaje vacío válido en nuestro protocolo. La función recibir primero obtiene dos bytes; comprueba que 1 <= n <= 128 antes de leer la carga. Decodificar UTF-8 estricto es otra validación.

```mermaid
flowchart TD
    A[Recibir 2 bytes] --> B{Longitud entre 1 y 128}
    B -->|No| X[Rechazar]
    B -->|Sí| C[Leer exactamente n]
    C --> D{Completo y UTF-8 válido}
    D -->|No| X
    D -->|Sí| E[Entregar texto]
```

sendall intenta enviar todos los bytes, no certifica que el receptor los interpretó. Un timeout de una operación recv limita espera de esa operación, pero no constituye plazo total de una conversación si llegan fragmentos sucesivos. El módulo fija tiempos de espera y usa pares de prueba y cargas diminutas; un servicio de red real necesita plazos globales, límites concurrentes y autenticación.

## Propiedades que faltan

El formato no cifra ni autentica mensajes, no identifica remitente humano, no maneja reintentos, secuencias, ni recuperación después de mensaje inválido. No es un servicio de producción. No acepta hosts ni puertos, no abre listeners públicos y no envía nada fuera del entorno local. Para diseños reales, elige protocolos y bibliotecas establecidos cuando sea posible.

**Práctica:** [04-E](laboratorios/04E-sockets.md). Verifica dos mensajes, carga UTF-8, tamaño rechazado y cierre anticipado en sockets propios. No uses direcciones o servicios remotos.

**Fuentes:** R11, R39 y R08.
