# 04-D — Manifiesto de integridad y estados verificables

[Índice](../README.md) · [Teoría](../05-archivos-integridad.md) · [Código](../codigo/integridad.py)

**Tiempo:** 60–75 min. **Alcance:** dos archivos generados en TemporaryDirectory y hashes en memoria. No recorre sistemas de archivos ni inspecciona archivos reales.

```bash
python3 codigo/integridad.py
```

```text
Inicial: {"reporte.txt": "igual", "inventario.txt": "igual"}
Tras cambio: {"reporte.txt": "distinto", "inventario.txt": "igual"}
Tras ausencia: {"reporte.txt": "distinto", "inventario.txt": "ausente"}
```

huella actualiza SHA-256 en bloques de 512 bytes y rechaza más de 4096 bytes. manifiesto toma únicamente dos nombres. comparar verifica nombres permitidos y estados de los objetos, no sigue deliberadamente enlaces simbólicos; presupone directorio propio sin cambios concurrentes. La referencia no se escribe a disco.

## Ensayo independiente

```python
import sys
from tempfile import TemporaryDirectory
from pathlib import Path
sys.path.insert(0, "codigo")
from integridad import manifiesto, comparar
with TemporaryDirectory() as t:
    d = Path(t)
    (d / "reporte.txt").write_bytes(b"prueba\n")
    (d / "inventario.txt").write_bytes(b"AS-001\n")
    m = manifiesto(d)
    assert comparar(d, m)["reporte.txt"] == "igual"
    (d / "reporte.txt").write_bytes(b"x" * 4097)
    assert comparar(d, m)["reporte.txt"] == "no_verificable"
    (d / "reporte.txt").unlink()
    assert comparar(d, m)["reporte.txt"] == "ausente"
```

Observa que no_verificable no significa igual ni necesariamente distinto. Si el sistema no puede acceder a un recurso es una incertidumbre que debe mantenerse.

## Desafío

Añade una prueba que compare datos de 512 y 513 bytes con hashlib.sha256 aplicado en una sola llamada. Explica por qué son iguales para cada dato aunque cambie división en bloques. Propón una mejora para validar que el manifiesto tenga versión y referencia confiable; no incluyas secretos. Identifica un límite de TOCTOU (comprobar ruta antes de abrir) y la necesidad de controlar escritores.

**Evidencia:** cuatro estados y razonamiento sobre integridad, autenticidad, cobertura y restauración. Al salir del bloque, la carpeta de ensayo se elimina.
