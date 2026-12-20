# 09-G — Entropía, min-entropía y distribución empírica

[Índice](../README.md) · [Teoría](../07-entropia.md) · [Código](../codigo/entropia.py)

**Tiempo:** 75–90 min. No analizar contraseñas ni tokens reales.
```bash
python3 -B codigo/entropia.py
```
Pesos [1,1,1,1] H=H∞=2; [7,1,1,1], H≈1.357, H∞≈.515, pmax .7; determinista 0. Calcula [1,1,2]: p=(1/4,1/4,1/2); H=1.5, H∞=1. Verifica:
```python
from entropia import medidas, empirica
assert medidas([1,1,2])["shannon"]==1.5
assert medidas([1,1,2])["min"]==1
assert empirica(b"ABABABAB")["shannon"]==empirica(b"AAAABBBB")["shannon"]==1
```
Ambas secuencias tienen mismo histograma, pero distinta estructura; ninguna observación certifica generador. Representa fuente X bit uniforme y Y=X: marginales 1, conjunta 1. Independiente Y: conjunta 2. Explica conocimiento de fase o estado. Prueba pesos negativos, todos cero y empírica vacía, registra excepción. Escribe comentario sobre por qué SP 800-90B requiere evaluación más que conteo. Evidencia: tabla p, información, contribución y comparación H∞, límites de muestra. No analizar material de fuente real.
