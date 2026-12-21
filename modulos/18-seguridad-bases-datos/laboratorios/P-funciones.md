# Laboratorio P — Funciones, procedimientos, triggers, search_path y privilegios

[Índice](../README.md) · [Teoría](../16-funciones.md) · [Código](../codigo/funciones.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/funciones.py
```

Salida observada:
```text
{'base': [], 'abierto': ['search_path', 'public']}
```

Valida propiedades declaradas, no seguridad efectiva de función.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import funciones as m; from modelo import preparar; assert m.revisar(m.BASE)==[]; assert m.revisar({**m.BASE,'"'"'public_execute'"'"':True,'"'"'writable'"'"':('"'"'app'"'"',)})==['"'"'search_path'"'"','"'"'public'"'"']; print('"'"'privilegio y búsqueda'"'"')'
```

Salida: `privilegio y búsqueda`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Funciones -q
```

Resultado observado: 5 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Compara invoker/definer y revisa el complemento PG 03; explica ownership.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
