# Laboratorio R — Puntuación CVSS 4.0 con traza

[Teoría](../21-cvss40-puntuacion.md) · [Código](../codigo/cvss40_puntuacion.py) · [Anexo G](../anexos/G-cvss40-puntuacion.md)

**Objetivo:** reproducir la interpolación de un vector sintético utilizando las tres tablas exactas de FIRST. Python 3.12 estándar, sin dependencias ni consultas externas en tiempo de ejecución.

## Preparación manual

Obtén las versiones Raw de los siguientes archivos del repositorio oficial y guárdalas en un directorio separado, por ejemplo `~/cvss40-referencia`. No copies a este repositorio ni edites su contenido:

- [cvss_lookup.js](https://github.com/FIRSTdotorg/cvss-v4-calculator/blob/c5b0d409ae9f57c44264c6ce5f27d89298e1d32a/cvss_lookup.js)
- [max_composed.js](https://github.com/FIRSTdotorg/cvss-v4-calculator/blob/c5b0d409ae9f57c44264c6ce5f27d89298e1d32a/max_composed.js)
- [max_severity.js](https://github.com/FIRSTdotorg/cvss-v4-calculator/blob/c5b0d409ae9f57c44264c6ce5f27d89298e1d32a/max_severity.js)
- [Licencia del proyecto de referencia](https://github.com/FIRSTdotorg/cvss-v4-calculator/blob/c5b0d409ae9f57c44264c6ce5f27d89298e1d32a/LICENSE)

Son recursos públicos de terceros. La descarga manual es la única preparación externa; mantén el laboratorio sin red después. Desde la carpeta del módulo:

```bash
export DATOS="$HOME/cvss40-referencia"
git hash-object "$DATOS/cvss_lookup.js" "$DATOS/max_composed.js" "$DATOS/max_severity.js"
python3 -B codigo/cvss40_puntuacion.py --datos "$DATOS"
python3 -B codigo/cvss40_validacion.py --datos "$DATOS"
```

Contrasta los hashes con la lección. Si no coinciden, detente: no cambies los hashes para que pase la prueba. Espera MacroVector 001211, valor de clase 7.0, reducción media 0.046875, previo 6.953125, score 7.0; 23 de 23 casos de referencia coinciden.

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
import os
from cvss40 import V
from cvss40_puntuacion import cargar_tablas,calcular
t=cargar_tablas(os.environ["DATOS"])
for sufijo in ("", "/E:P", "/E:U", "/CR:M", "/CR:L", "/E:P/CR:M", "/MSI:S", "/S:P"):
    r=calcular(V+sufijo,t)
    print(sufijo or "base",r["tipo"],r["macro"],r["score"])
PY
```

Resultados esperados respectivamente: 8.8, 7.8, 6.7, 8.0, 7.9, 7.0, 9.7, 8.8. Explica los cambios usando amenaza, requisitos y safety. S suplementaria no modifica el número.

## Pruebas negativas

```bash
python3 -B -m unittest discover -s tests -p test_cvss40_puntuacion.py -v
```

Reconstruye el resultado del ejemplo con papel o planilla. Comprueba selección de máximo, distancia, profundidad, contribución y denominador. El laboratorio J permanece disponible sin las tablas; R profundiza en scoring, no reemplaza J.
