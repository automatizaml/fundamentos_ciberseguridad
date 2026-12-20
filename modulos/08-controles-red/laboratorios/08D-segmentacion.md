# 08-D — Matriz de segmentación y regresión de flujos

[Índice](../README.md) · [Teoría](../09-segmentacion-contenedores.md) · [Código](../codigo/segmentacion.py)

**Tiempo:** 60–90 min. Sin Docker/cluster, offline.
```bash
python3 -B codigo/segmentacion.py
```
Primer inventario: falta backup→datos (backup-lectura), prohibido proxy→datos (postgres-tls). Segundo conforme. Interpreta conjuntos requeridos R, prohibidos P y A actual: R−A, A∩P, A−(R∪P); por qué una lista P incompleta no justifica extras. Añade proxy→gestión SSH, que no estaba prohibido explícitamente: extra. Crea contrato contradictorio y observa ValueError.

Dibuja redes 10.8.1–5.0/24 y, si deseas, prefijos IPv6 2001:db8:8:1–5::/64. Matriz incluye puertos/proto/familia, origen de retorno y propietario. No publicar DB, app directa ni gestión; indicar excepciones documentadas incluidas en contrato. Explica por qué porciones A→B, B→C no prueban A→C, y riesgo de compromiso de B. Añade test para un nuevo flujo y otro prohibido. Evidencia: diagrama, salida y matriz. No crear VLAN, redes o contenedores.
