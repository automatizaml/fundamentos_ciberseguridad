# 06-H — Varint QUIC y head-of-line blocking

[Índice](../README.md) · [Teoría](../10-quic-http3.md) · [Código](../codigo/quic_modelo.py)

**Tiempo:** 75–90 min. Offline, no QUIC real ni cifrado. 
```bash
python3 -B codigo/quic_modelo.py
```
1. Para 64 decimal, longitud 2, prefijo binario 01 y valor 0x0040; bytes 4040. Para 16384, pasa a 4 bytes, prefijo 10 (80004000); para 2^30, 8. Repite con 127, 1024 y 2^62−1. Explica por qué no sirve leer siempre 4 bytes.
2. Decodificación: t=1<<(primer_byte>>6). Enmascara (1<<(8*t-2))-1. Comprueba offset y largo antes de leer. Python int arbitrario, límites de protocolo explícitos. 
```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from quic_modelo import codificar,decodificar
b=codificar(64)
assert b.hex()=="4040"
assert decodificar(b)==(64,2)
try:
    decodificar(b[:1])
except ValueError:
    print("truncado rechazado")
else:
    raise AssertionError("faltó validar")
PY
```
3. Orden de llegada ["B0","B1","A1","A0"]; antes de A0 TCP entrega ninguno por espacio lógico único; modelo streams entrega B0,B1. Dibuja línea temporal y prueba otro orden ["A0","B1","A1","B0"], predice entrega progresiva. 
4. Discute límite importante: si mismo paquete QUIC llevaba A0 y B0, la pérdida puede bloquear ambos; congestión compartida y QPACK pueden introducir espera. 
5. Compare HTTP/2 vs HTTP/3 con/sin pérdida, TLS integrado y migración. Explica por qué UDP 443 permitido no demuestra h3 negociado.
**Evidencia:** codificaciones, prueba truncada, tabla HOL, limitación y decisión hipotética de despliegue. No abrir puerto ni usar QUIC activo.
