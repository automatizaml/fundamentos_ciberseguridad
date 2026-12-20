# 07-C — Cálculo de caminos y alternativa ante falla

[Índice](../README.md) · [Teoría](../04-routing-dinamico.md) · [Código](../codigo/grafo_rutas.py)

**Tiempo:** 60 min. Grafo offline, ningún protocolo de routing vivo.
```bash
python3 -B codigo/grafo_rutas.py
```
1. Dibuja R1—R2 costo10, R2—R3 costo10, R1—R3 costo35, R3—R4 costo5. Calcula distancias desde R1: 0/10/20/25 por relajación; camino 25.
2. Elimina enlace R2-R3 en copia en ambas direcciones: ruta R1-R3-R4 costo40. Distingue cálculo de tiempo real de convergencia.
3. Agrega enlace R2-R4 de costo12 en copia. Predice costo22, ejecuta:
```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from grafo_rutas import G,camino
g={k:v.copy() for k,v in G.items()}
g["R2"]["R4"]=12;g["R4"]["R2"]=12
assert camino(g,"R1","R4")=={"costo":22,"camino":["R1","R2","R4"]}
PY
```
4. Caso enlace negativo debe rechazarse; nodo desconectado None. No es OSPF: no adyacencia, LSDB, flooding, convergencia ni BGP/política. Explica por qué AS_PATH no es costo Dijkstra.
**Evidencia:** tabla de distancias, camino anterior/alternativo, prueba negativa, explicación protocolos.
