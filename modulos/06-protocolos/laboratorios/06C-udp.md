# 06-C — UDP real y observación de datagramas sintéticos

[Índice](../README.md) · [Teoría](../04-udp.md) · [Código](../codigo/udp_datagramas.py)

**Tiempo:** 45–60 min. Ambos extremos se ligan a 127.0.0.1, puertos del SO; dos datagramas propios. No hay escucha fuera del host, búsqueda de servicios, broadcast real ni generación de carga.

```bash
python3 -B codigo/udp_datagramas.py
```

Salida esperada típica del entorno probado: SAD-A, SAD-B, pares_correctos True; puertos variables; observación sintética [2,1,2,4] produce faltantes [3], duplicados [2], desorden True. El orden de UDP no es garantía, aun si prueba en loopback se repite en orden. 
1. Compara dos sendto (5 bytes cada uno) con flujo TCP. Explica por qué recvfrom devuelve un datagrama y dirección, no EOF. Longitud wire UDP = 8+5=13 cada uno.
2. Modelo offline: IDs [1,2,3,4] observados [1,3,4,3,9]. Espera faltante [2], duplicado [3], extra [9], desorden False entre primeras llegadas conocidas. No simula pérdida de red real. 
3. Ejecuta:
```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from udp_datagramas import observar_ids
assert observar_ids([1,2,3,4],[1,3,4,3,9]) == {
    "faltantes":[2],"duplicados":[3],"inesperados":[9],"desorden":False}
PY
```
4. Diseña reglas conceptuales de buffering y caducidad de telemetría, justificando qué muestras descartarías. No crear protocolo confiable de producción; aplica QUIC cuando sus propiedades convengan.
5. Calcula 1472 IPv4 y 1452 IPv6 para MTU 1500 con cabeceras base; indica que PMTU y encapsulaciones pueden reducir.
**Evidencia:** resultados reales y simulados diferenciados, cálculos, limitaciones.
