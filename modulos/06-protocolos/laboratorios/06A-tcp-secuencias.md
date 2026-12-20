# 06-A — Leer TCP y seguir la máquina de estados

[Índice](../README.md) · [Teoría](../02-tcp-estructura-estados.md) · [Código](../codigo/tcp_secuencias.py)

**Tiempo:** 60–90 min. **Alcance:** bytes sintéticos offline, sin sockets. Requisitos: Python 3.10+, módulo 05, endianidad.

1. Desde la carpeta del módulo ejecuta `python3 -B codigo/tcp_secuencias.py`. Construye tabla con sentido, SEQ, ACK, datos, SYN/FIN y siguiente SEQ de los nueve eventos. Predice primera sin mirar código. SYN A 1000→1001, SYN B 5000→5001; 120 bytes A→1121; FIN A→1122; FIN B→5002. 
2. La cabecera base usa `struct.unpack_from("!HHIIBBHHH", segmento)`: H=16, I=32, B=8, ! red; comprueba tamaño 20. Para flags, máscara bit a bit. 0x18=ACK/PSH. Offset 0x50>>4=5 palabras. Campo ventana=4096 (sin negociar escala). No valida checksum.
3. Prueba en memoria:

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from tcp_secuencias import siguiente
assert siguiente(1000,0,True)==1001
assert siguiente(1001,120)==1121
assert siguiente(2**32-1,1)==0
PY
```

4. Ejercicio: suponiendo dos tramos de carga 20 y 30 en A desde 1001, ¿cuál ACK acumulativo tras ambos? 1051. Si llega segundo pero no primero, ACK continúa 1001; SACK podría informar bloque 1021–1051. Explica por qué ACK puro no cambia secuencia. 
5. Dibuja estado de A/B en SYN, ESTABLISHED, FIN-WAIT, CLOSE-WAIT, TIME-WAIT. No esperes observar estados instantáneos en host porque ocurren rápidamente. Calcula RTO aritmético y BDP de 6.3. 
6. Agrega una prueba propia de cabecera offset 4 (inválida) y offset 6 (24 bytes con opciones, opacas).

**Evidencia:** tabla, salida, cálculo y prueba. **Límite:** no es pila TCP; no realiza handshake real ni simula todo estado del kernel. 
