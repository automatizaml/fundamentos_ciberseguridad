# 08-A — Motor de firewall de primer match

[Índice](../README.md) · [Teoría](../02-firewall-reglas.md) · [Código](../codigo/politica.py)

**Tiempo:** 60–90 min. Python 3.12; offline, sin instalar reglas. Objetivo: obtener veredicto y regla para cada flujo.

Desde la carpeta de módulo ejecuta:
```bash
python3 -B codigo/politica.py
```
Compara cuatro decisiones: web4 allow, entrada 22 deny default, app-db allow forward, web6 allow. Construye a mano tabla de coincidencias por condición. Elige tres casos: UDP443, salida output y gestión desde red distinta. No uses IP reales.

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from politica import Paquete, Regla, REGLAS, decidir
p=Paquete("198.51.100.4","192.0.2.10","tcp","input",443,51000)
print(decidir(p,REGLAS))
bloqueo=Regla("temporal","input","198.51.100.0/24","192.0.2.10/32","tcp","deny",(443,443))
print(decidir(p,[bloqueo,*REGLAS]))
print(decidir(p,[*REGLAS,bloqueo]))
PY
```
Predicción: allow web4, deny temporal, allow web4. Explica por qué no gana automáticamente /24. Prueba IPv6, protocolos y puerto 0 (ValueError). Agrega regla ficticia limitada por origen/puerto y caso negativo. El motor no sabe de rutas ni estado. Restablecer copia de la lista original, no modificar host. Entrega tabla con IP, cadena, protocolo, puertos, ID, acción, esperado/observado.
