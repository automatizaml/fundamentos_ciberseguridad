# 06-D — DNS octeto a octeto

[Índice](../README.md) · [Teoría](../06-dns-wire-seguridad.md) · [Código](../codigo/dns_binario.py)

**Tiempo:** 90–120 min. Mensaje artificial offline, no recursión ni consultas reales. 
```bash
python3 -B codigo/dns_binario.py
```
Observado: ID 4660, QR/RD/RA true, TC false, rcode0, pregunta portal.sad.example., A IN, TTL300, 192.0.2.10.

1. Señala los primeros 12 bytes, QNAME (20 bytes: 7+4+8+1=20), QTYPE/QCLASS 4 bytes y RR respuesta 16 bytes. Verifica tamaño: 12+20+4+16=52. 
2. QNAME usa longitudes 06,03,07, termina 00. El puntero c00c apunta a offset12. En lector, pos sigue el puntero y fin preserva posición original posterior a referencia, de modo que RR TYPE se lee en lugar correcto.
3. TTL=0x0000012c=300, RDATA 4 bytes. Relaciona nombre, propietario, tipo y clase.
4. Negativos: truncar último byte en copia; puntero inválido en objeto independiente (no transmitir); nombre demasiado largo. Ejecuta:
```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from dns_binario import leer,muestra
b=muestra()
assert len(b)==52
assert leer(b)["respuestas"][0]["ttl"]==300
try:
    leer(b[:-1])
except ValueError as e:
    print("rechazo esperado:", e)
else:
    raise AssertionError("se aceptó entrada incompleta")
PY
```
5. Examina parser: limita bytes, QD/AN, tipo A/AAAA; no interpreta EDNS/DNSSEC/authority, no acepta cualquier nombre wire, no comprueba que puntero sea a inicio de etiqueta validado por norma completa; no usar con entradas de red reales. Discute qué requeriría biblioteca probada.
6. Explica NXDOMAIN vs NODATA vs SERVFAIL y qué protege DoH vs DNSSEC. No consultar terceros; aplica casos documentales.
**Evidencia:** tabla offsets/campos, salida, errores y límites.
