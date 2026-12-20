# 06-B — TCP real, flujo de bytes y framing

[Índice](../README.md) · [Teoría](../01-transporte-sockets.md) · [Código](../codigo/tcp_loopback.py)

**Tiempo:** 75–90 min. **Alcance:** proceso Python y dos sockets TCP 127.0.0.1, puerto asignado por SO. No listeners wildcard, red de terceros ni datos reales. 

```bash
python3 -B codigo/tcp_loopback.py
```

Resultado observado: mensajes SAD-uno y SAD-dos, respuesta OK, fin_escritura True; extremos 127.0.0.1 con puertos dinámicos. El servidor se liga a puerto 0, consulta getsockname, acepta solo conexión que crea el cliente. TCP realiza establecimiento y cierre de manera real mediante kernel. No hacemos captura viva. 

## 1. Entender código
- codificar: longitud de mensaje en 4 bytes big-endian + bytes. Limita 1..1024. No usar recv(1024) como delimitador.
- leer_exacto: acumula hasta n o EOFError si termina flujo; timeout de operaciones heredado, no deadline total contra peer hostil.
- recibir: lee exactamente 4, valida longitud y lee carga.
- demo: cliente envía dos codificaciones concatenadas, con primer sendall de 2 bytes y siguiente resto. No se asegura qué cantidad devuelve cada recv; el diseño reconstruye. 
- shutdown(SHUT_WR): EOF receptor, pero éste devuelve OK y cliente lee. La escritura en una dirección termina, la otra sigue.

```python
import struct
assert struct.pack("!I", 7).hex() == "00000007"
```

## 2. Casos de error y extensión
Ejecuta suite. test_eof crea socketpair (par local propio) y cierra escritura tras 2 bytes, lector exige 4, entra en EOFError; test_recibir_longitud rechaza 1025 antes de reservar/leer más. Agrega caso de mensaje longitud 1 y de 1024 en memoria. No amplíes server a host externo. 
¿Por qué sendall correcto no equivale a commit en DB? Explica estado de transporte y confirmación de negocio. 
**Evidencia:** salida con endpoints locales, dos mensajes, respuesta y explicación de half-close. Limpieza: context managers cierran sockets. Si el entorno no permite socket, documenta error sin aumentar privilegios.
