# 09-A — Bits, octetos, endian y XOR

[Índice](../README.md) · [Teoría](../01-bits-y-modelos.md) · [Código](../codigo/bits.py)

**Tiempo orientativo:** 60–75 min. Python 3.12, sin red, datos artificiales. Desde módulo:
```bash
python3 -B codigo/bits.py
```
Predice: big 1234 4660; little 3412 4660; XOR 99; rotación 0x23. Dibuja los bits y pesos de 0x1234. Decodifica los **mismos bytes** con endian opuesto, compara 13330. Usa un intérprete desde carpeta codigo o notebook propio con import bits (en Bash: PYTHONPATH=codigo python3). Comprueba:
```python
from bits import empaquetar, desempaquetar, xor, rotar_izq
assert empaquetar(255,2).hex()=="00ff"
assert empaquetar(255,2,"little").hex()=="ff00"
assert desempaquetar(bytes.fromhex("1234"),"little")==13330
assert xor(xor(b"ABC",b"XYZ"),b"XYZ")==b"ABC"
assert rotar_izq(0x91,8)==0x91
```
Prueba empaquetar(256,1), XOR de longitudes distintas y palabra 256 con ancho8, anota ValueError. Explica por qué truncar silenciosamente es un problema. Construye textos ficticios con LF y CRLF y muestra bytes distintos, sin firmar documentos. Compara bit_length y longitud fija y representa 0x91 rotado 2 bits. Entrega tabla entero/hex/binario/endian, resultados negativos y explicación XOR ≠ cifrado. Recuperación: eliminar variables o cerrar sesión; no se escriben archivos.
