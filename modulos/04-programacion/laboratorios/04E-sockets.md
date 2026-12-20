# 04-E — Mensajes entre sockets locales

[Índice](../README.md) · [Teoría](../06-sockets.md) · [Código](../codigo/mensajes.py)

**Tiempo:** 75–100 min. **Alcance:** dos sockets propios conectados con socketpair. No hay escaneo, IP remota ni listener público. No cambies el diseño para conectarlo a otros sistemas.

```bash
python3 codigo/mensajes.py
```

Salida observada:
```text
['estado: OK', 'respaldo: á']
```

El emisor codifica texto UTF-8, limita bytes, empaqueta longitud en dos bytes big endian y usa sendall. exactos no presupone que recv entrega lo solicitado. recibir valida longitud antes de leer y decodifica estrictamente. Socketpair en Linux es comunicación local; no mide latencia TCP de una red. El contexto with cierra ambos extremos.

## Experimento: encuadrar dos mensajes

```python
import sys, socket
sys.path.insert(0, "codigo")
from mensajes import enviar, recibir
a, b = socket.socketpair()
with a, b:
    a.settimeout(2)
    b.settimeout(2)
    enviar(a, "SAD")
    enviar(a, "día")
    assert recibir(b) == "SAD"
    assert recibir(b) == "día"
```

Predice la longitud de "día" en UTF-8: 4 bytes; cabecera 00 04. La longitud no incluye los dos bytes de cabecera.

## Prueba negativa local

```python
import struct
a, b = socket.socketpair()
with a, b:
    a.settimeout(2)
    b.settimeout(2)
    a.sendall(struct.pack("!H", 129))
    try:
        recibir(b)
    except ValueError:
        print("Longitud rechazada")
    else:
        raise AssertionError("Se aceptó longitud no permitida")
```

El propio emisor de prueba envía solo cabecera de datos ficticios; el receptor rechaza antes de esperar 129 bytes. Ejecuta la suite para observar cierre anticipado y UTF-8 inválido en pares propios. La prueba de dos envíos no demuestra que recv recibió fragmentos específicos; el contrato funciona independientemente de ese reparto.

## Desafío

Define un mensaje de exactamente 128 bytes (64 «á»), y otro de 130. Prueba que solo el primero se envía/recibe. Explica diferencia entre un timeout por operación y un plazo total de conversación; no implementes un servidor accesible. Si socketpair no está disponible, registra la limitación (no abras un puerto para sustituirlo). **Evidencia:** mensajes válidos, dos rechazos y límites de seguridad: no autentica, no cifra ni valida permisos.
