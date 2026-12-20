# 07-B — Selección de tablas por origen y marca

[Índice](../README.md) · [Teoría](../03-politica-y-asimetria.md) · [Código](../codigo/politica_rutas.py)

**Tiempo:** 60–90 min. Regla y tabla de Python exclusivamente, no reglas iproute2 reales.
```bash
python3 -B codigo/politica_rutas.py
```
1. Lee REGLAS: 50 restricción mark7, 100 especial origen 10.7.2/24, 1000 principal. Cada tabla aplica LPM. 
2. Caso .2.8→203.0.113.3 marca0: especial, wan2. .2.8→198.51.100.5 marca0: especial sin ruta, principal. Marca7: unreachable antes de cualquiera.
3. Copia tabla especial y agrega default unicast; observa que si regla coincide, default de esa tabla termina búsqueda incluso si otra tabla tiene ruta más específica. No modificar kernel.
```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from politica_rutas import resolver,TABLAS,REGLAS
r=resolver("10.7.2.8","198.51.100.5",0,REGLAS,TABLAS)
assert r["pasos"]==[(100,"especial","sin_ruta"),(1000,"principal","unicast")]
PY
```
4. Dibuja dos WANs y retorno. Si SNAT ocurre en R1 y retorno via R2 sin estado sincronizado, ¿qué evidencia necesitas? tabla NAT/ruta y política de ambos sentidos, no probar producción.
5. Consulta opcional en VM propia: ip rule show, ip -4 route show table local. Si netlink bloqueado, declarar no observado.
**Evidencia:** tres secuencias de reglas, diagrama y límites RPDB simplificada.
