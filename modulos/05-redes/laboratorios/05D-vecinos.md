# 05-D — Comparar referencia ARP sintética

[Índice](../README.md) · [Teoría](../04-arp-y-vecinos.md) · [Código](../codigo/vecinos.py)

**Tiempo:** 45–60 min. **Alcance:** listas y MAC ficticias; no lee ni modifica caché real y no emite ARP.

```bash
python3 codigo/vecinos.py
```

| VLAN | IP inventada | Resultado observado |
|---:|---|---|
| 10 | 192.0.2.1 | coincide |
| 20 | 192.0.2.1 | revisar_cambio |
| 10 | 192.0.2.5 | sin_referencia |

La clave es (VLAN,IP); el valor referencia es MAC. Ambas VLAN usan número IPv4 igual deliberadamente para demostrar asociación por ámbito; no es el plan de red recomendado del caso SAD. La función valida VLAN y MAC textual canónica y utiliza IPv4Address. Devuelve estados sin reproducir MAC en el reporte. No concluye compromiso: las referencias deben estar aprobadas, vigentes y asociadas al enlace o dominio correcto.

## Experimentos

```python
import sys
sys.path.insert(0,"codigo")
from vecinos import revisar, REFERENCIA
r=revisar(REFERENCIA,[(20,"192.0.2.1","02:00:00:00:00:02")])
assert r[0]["estado"]=="coincide"
r=revisar(REFERENCIA,[(30,"192.0.2.1","02:00:00:00:00:02")])
assert r[0]["estado"]=="sin_referencia"
try:
    revisar(REFERENCIA,[ (10,"192.0.2.1","no-mac") ])
except ValueError:
    print("Formato rechazado")
```

Explica por qué el dato no es válido y cómo manejarías una referencia duplicada. Si una MAC cambia legítimamente al migrar VM, qué revisión de autorización y cambios necesitas para actualizar referencia.

Consulta anexo Linux/Windows y, opcionalmente en una VM aislada propia, identifica qué consulta **de lectura** muestra vecinos; no generes solicitudes para poblar la caché, ni compartas salidas reales. Si tabla vacía, registra que no hay observaciones visibles, no que no existan dispositivos.

**Evidencia:** tres estados, límite de contexto temporal y propuesta de corroboración. No implementar modificación ni envío de tramas.
