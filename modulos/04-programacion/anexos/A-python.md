# Anexo 04-A — Catálogo Python y biblioteca estándar

[Índice](../README.md) · [Regex](B-regex.md) · [Shell](C-shell.md) · [Git y pruebas](D-git-pruebas.md)

Sintaxis de Python 3.10+ (programas verificados con 3.12). Fragmentos para consola propia; no ejecutar como un único script. **E** = expresión u observación de datos ficticios; **L** = operación sobre archivo/objeto del laboratorio; **C** = depende de importación, entorno o recurso propio. Cada importación necesaria se indica. Los nombres y archivos son los de este curso. Para ejemplos de archivos temporales utiliza:

```python
from tempfile import TemporaryDirectory
from pathlib import Path
t = TemporaryDirectory()
d = Path(t.name)
p = d / "registro.txt"
p.write_text("SAD-demo\n", encoding="utf-8")
```

Cuando termines, cierra archivos abiertos y llama t.cleanup(). No reutilices una ruta real.

## 1. Tipos, operadores y estructuras

| Tipo | Ejemplo Python | Resultado / propósito |
|---|---|---|
| E | `type(5)` | int, inspección de tipo |
| E | `type(True) is int` | False, contrato que excluye bool |
| E | `isinstance(True, int)` | True por subclase |
| E | `int("5")` | 5, conversión explícita; texto inválido da ValueError |
| E | `str(5)` | "5", representación textual |
| E | `bool("false")` | True, no interpreta semántica |
| E | `None is None` | True, identidad del marcador de ausencia |
| E | `5 >= 4 and not False` | True, conjunción y negación |
| E | `7 // 2` | 3, división por piso para enteros |
| E | `7 % 2` | 1, resto |
| E | `min([3,1,2])` | 1 |
| E | `max([3,1,2])` | 3 |
| E | `sum([1,2,3])` | 6 |
| E | `len("á")` | 1 carácter Unicode en este ejemplo |
| E | `len("á".encode("utf-8"))` | 2 bytes |
| E | `b"OK".decode("utf-8")` | "OK", decodificación |
| E | `(255+1) & 0xff` | 0, reducción didáctica a 8 bits |
| E | `f"AS-{5:03d}"` | AS-005 |
| E | `"portal-demo".startswith("portal")` | True, prefijo |
| E | `" OK ".strip()` | "OK", quita bordes; no usar si protocolo exige espacios exactos |
| E | `"OK,ERROR".split(",")` | lista simple; no parser CSV |
| E | `"\n".join(["A","B"])` | une cadenas con LF |
| E | `"estado=OK".partition("=")` | prefijo, separador, sufijo |
| E | `"SAD".lower()` | "sad"; normalizar solo si contrato permite |
| E | `[1,2,3][0]` | 1, primer elemento |
| E | `[1,2,3][-1]` | 3, índice negativo válido en Python |
| E | `[1,2,3][1:]` | [2,3] |
| E | `[x for x in range(5) if x>=3]` | [3,4] |
| E | `list(range(1,4))` | [1,2,3], límite final excluido |
| E | `list(enumerate(["A","B"], 1))` | [(1,"A"),(2,"B")] |
| E | `list(zip(["A","B"],[1,2]))` | pares por posición |
| E | `sorted(["AS-003","AS-001"])` | orden determinístico |
| E | `set(["A","A","B"])` | conjunto sin duplicados |
| E | `{"A","B"} & {"B","C"}` | intersección {"B"} |
| E | `{"A","B"} - {"B"}` | diferencia {"A"} |
| E | `"A" in {"A":1}` | pertenencia de clave |
| E | `{"criticidad":5}.get("respaldo")` | None si falta; distinguir falta de False |
| E | `{**{"a":1}, "a":2}` | copia superficial con sobreescritura |
| E | `dict(sorted({"b":2,"a":1}.items()))` | diccionario con orden de inserción a,b |
| E | `all(x>0 for x in [1,2])` | True; all de iterable vacío es True |
| E | `any(x>4 for x in [1,5])` | True; any de vacío es False |
| C | `from collections import Counter; Counter(["OK","ERROR","OK"])` | cuenta categorías |
| C | `from dataclasses import dataclass` | decorador de estructuras; no validación automática |

## 2. Fechas, CSV y JSON

| Tipo | Ejemplo Python | Resultado / propósito |
|---|---|---|
| C | `from datetime import datetime,timezone; datetime.now(timezone.utc).isoformat()` | fecha UTC consciente de zona |
| C | `datetime.strptime("2026-01-01","%Y-%m-%d")` | valida fecha semántica; requiere import anterior |
| C | `datetime.strptime("2026-02-30","%Y-%m-%d")` | ValueError, fecha inválida |
| C | `from datetime import date; date.fromisoformat("2026-01-01")` | fecha ISO válida |
| C | `import json; json.loads('{"ok":false}')` | {"ok": False} |
| C | `json.dumps({"b":2,"a":1},sort_keys=True)` | representación ordenada |
| C | `json.dumps({"texto":"día"},ensure_ascii=False)` | conserva texto Unicode; codificación de salida depende terminal |
| C | `json.dumps({"n":float("nan")},allow_nan=False)` | ValueError, impide NaN no estándar |
| C | `json.loads('{"n":1,"n":2}')` | por defecto conserva última clave; validar duplicados según contrato |
| C | `import csv,io; list(csv.reader(io.StringIO('a,"b,c"\n')))` | interpreta campo con coma |
| C | `list(csv.DictReader(io.StringIO("id,estado\nA,OK\n"),strict=True))` | diccionarios de filas, strings |
| C | `io.StringIO("a,b\n",newline="")` | objeto de texto en memoria para parser CSV |
| C | `from decimal import Decimal; Decimal("0.1")+Decimal("0.2")` | decimal exacto en este cálculo; contextos pueden redondear |

## 3. Archivos, rutas, hashes y lectura acotada

| Tipo | Ejemplo Python | Resultado / propósito |
|---|---|---|
| C | `from pathlib import Path; Path("datos") / "activos.csv"` | construye ruta portable |
| E | `p.name` | nombre último del archivo de práctica |
| E | `p.suffix` | .txt |
| E | `p.parent` | directorio padre |
| C | `p.exists()` | existencia observada, no garantía futura |
| C | `p.is_file()` | tipo de recurso observado |
| C | `p.is_symlink()` | indicador de enlace |
| C | `p.stat().st_size` | tamaño observado en bytes |
| C | `p.read_text(encoding="utf-8")` | contenido completo del pequeño fixture; no lectura sin límite de fuente desconocida |
| C | `p.read_bytes()` | bytes del pequeño fixture |
| L | `p.write_text("otro registro\n",encoding="utf-8")` | sobrescribe solo archivo propio |
| L | `p.write_bytes(b"SAD-demo\n")` | repone contenido conocido |
| C | `import hashlib; hashlib.sha256(b"OK").hexdigest()` | huella 64 hex |
| C | `h=hashlib.sha256(); h.update(b"O"); h.update(b"K"); h.hexdigest()` | huella igual por fragmentos |
| C | `import stat; stat.S_IMODE(p.stat().st_mode)` | bits de modo reportados; Windows no equivale a POSIX |
| L | `(d/"copia.txt").write_bytes(p.read_bytes())` | copia bytes de fixture propio |
| C | `(d/"copia.txt").read_bytes()==p.read_bytes()` | compara copia con fuente |
| L | `(d/"copia.txt").unlink(missing_ok=True)` | elimina copia propia |
| C | `from tempfile import TemporaryDirectory` | fábrica de temporales, usar contexto |
| L | `t.cleanup()` | elimina directorio temporal de ensayo; solo al finalizar |

Lectura con límite (no uses read_bytes sin límite para una entrada externa):
```python
with p.open("rb") as f:
    b = f.read(4097)
if len(b) > 4096:
    raise ValueError("límite")
```

## 4. Depuración, procesos y comunicación local

| Tipo | Ejemplo | Resultado / propósito |
|---|---|---|
| C | `import sys; sys.version_info[:3]` | versión de runtime |
| C | `sys.executable` | ruta de Python; no publicar metadatos privados |
| C | `import platform; platform.system()` | plataforma reportada |
| C | `import os; os.getpid()` | PID propio |
| C | `import os; os.getppid()` | padre propio |
| C | `import struct; struct.pack("!H", 2).hex()` | 0002 |
| C | `struct.unpack("!H",b"\x00\x02")[0]` | 2 |
| C | `import socket; socket.socketpair` | referencia a fábrica de par local (ejecutar 04-E para uso y limpieza) |
| C | `import subprocess; subprocess.run([sys.executable,"--version"],capture_output=True,text=True,timeout=5).returncode` | retorno de proceso propio definido |
| C | `import time; time.monotonic()` | reloj monotónico para diferencias de tiempo, no fecha UTC |
| C | `import argparse; argparse.ArgumentParser()` | construye parser sin ejecutar comandos |
| C | `import unittest; unittest.TestCase` | clase para pruebas |
| C | `import logging; logging.getLogger("sad-demo")` | obtiene logger; niveles y destino dependen configuración |

No uses exec/eval, serialización de objetos arbitrarios, shell=True con texto no confiable ni rutas introducidas sin validación en estas prácticas. Fuentes R33–R40, R22. Ejemplos de referencia, no todos ejecutados.
