# 04-H — Versionar código, revisar diff y asociar pruebas

[Índice](../README.md) · [Teoría](../09-git-y-entornos.md) · [Anexo Git](../anexos/D-git-pruebas.md)

**Tiempo:** 60–90 min. **Alcance:** repositorio local nuevo, temporal, sin remoto. Git 2.28+ para --initial-branch y Python 3.10+. Comandos para Bash GNU/Linux. En Windows puedes leer la práctica y usar un entorno Bash propio si existe; no se comprobó esa plataforma.

No ejecutes los comandos dentro del repositorio del curso. Utiliza una sesión Bash dedicada y crea carpeta privada nueva. Las variables y configuración local no deben afectar otros proyectos. No uses identidades reales ni datos secretos de ningún tipo. 

```bash
umask 077
g="$(mktemp -d)"
printf 'Repositorio de ensayo: %s\n' "$g"
export GIT_CONFIG_NOSYSTEM=1
export GIT_CONFIG_GLOBAL=/dev/null
git -C "$g" init --initial-branch=main --template=
git -C "$g" config --local user.name "Estudiante Demo"
git -C "$g" config --local user.email "estudiante@example.invalid"
git -C "$g" config --local commit.gpgsign false
git -C "$g" remote -v
```

remote -v no debe mostrar nada. Se omiten configuración global y del sistema en esta sesión de práctica; la identidad se asigna solo al repo creado. La plantilla vacía evita incorporar hooks de una plantilla. No necesitamos firmar commits ficticios.

## 1. Primera versión

```bash
printf '__pycache__/\nresultados/\n' > "$g/.gitignore"
cat > "$g/regla.py" <<'PY'
def revisar(errores):
    return errores >= 3
PY
cat > "$g/test_regla.py" <<'PY'
import unittest
from regla import revisar
class Prueba(unittest.TestCase):
    def test_regla(self):
        self.assertTrue(revisar(3))
        self.assertFalse(revisar(2))
PY
(cd -- "$g" && python3 -B -m unittest -v)
git -C "$g" status --short
git -C "$g" add -- .gitignore regla.py test_regla.py
git -C "$g" diff --cached
git -C "$g" commit -m "Regla didáctica y prueba"
git -C "$g" status --short
```

Hay un test que verifica la frontera. Usamos Python -B desde la primera ejecución en una carpeta nueva para no generar caché de bytecode: un cambio rápido del mismo tamaño podría reutilizar bytecode previo con invalidación por timestamp. git status --short final debe estar vacío; .gitignore también prevé __pycache__ para ejecuciones normales. git diff --cached mostró lo preparado antes de confirmar.

## 2. Cambiar política explícitamente

```bash
git -C "$g" switch -c umbral-cuatro
cat > "$g/regla.py" <<'PY'
def revisar(errores):
    return errores >= 4
PY
git -C "$g" diff -- regla.py
(cd -- "$g" && python3 -B -m unittest -v)
```

Resultado esperado: falla la prueba, porque revisar(3) ahora False. Esto no indica ataque, sino divergencia entre política y contrato vigente. Si el cambio fue autorizado dentro del caso ficticio, cambia conscientemente contrato y prueba, agrega ambos límites:

```bash
cat > "$g/test_regla.py" <<'PY'
import unittest
from regla import revisar
class Prueba(unittest.TestCase):
    def test_regla(self):
        self.assertTrue(revisar(4))
        self.assertFalse(revisar(3))
PY
(cd -- "$g" && python3 -B -m unittest -v)
git -C "$g" add -- regla.py test_regla.py
git -C "$g" diff --cached
git -C "$g" commit -m "Cambio explícito de umbral a cuatro"
git -C "$g" log --oneline --all --decorate
git -C "$g" diff main..umbral-cuatro
```

Dos commits y ramas. Compara evidencia de pruebas antes/después; revisa por qué modificar la prueba es correcto solo cuando el requisito cambió deliberadamente. Si fuera bug, corrige código conservando expectativa.

## 3. Cierre

Anota versión git --version y los dos hashes locales, sin confundirlos con commits del curso. Cierra la sesión dedicada para descartar variables de configuración. Si deseas eliminar el ensayo, verifica la ruta mostrada por printf y usa el administrador de archivos para eliminar solo esa carpeta temporal identificada. No uses git clean, reset --hard, comandos recursivos indiscriminados ni push. La verificación técnica del curso ejecutó el mismo flujo en un TemporaryDirectory, limpiado por Python.

**Evidencia:** status, diff preparado, los dos resultados de pruebas y log. Explica por qué .gitignore no elimina archivos previamente rastreados y por qué un commit no sustituye una firma ni restauración. Referencia R41.
