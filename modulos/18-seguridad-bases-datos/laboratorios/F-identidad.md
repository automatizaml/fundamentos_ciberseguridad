# Laboratorio F — Identidad de usuario, autorización por objeto, ACL y tenant

[Índice](../README.md) · [Teoría](../06-identidad.md) · [Código](../codigo/identidad.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/identidad.py
```

Salida observada:
```text
{'leer_A': True, 'leer_B': False, 'lector_firma': False}
```

Identidades sintéticas de autoridad cerrada; no autenticación.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import identidad as m; from modelo import preparar; a=m.resolver('"'"'ana'"'"','"'"'A'"'"'); assert m.autorizado(a,'"'"'firmar'"'"','"'"'A'"'"'); assert not m.autorizado(a,'"'"'firmar'"'"','"'"'B'"'"'); assert not m.autorizado(m.resolver('"'"'leo'"'"','"'"'A'"'"'),'"'"'firmar'"'"','"'"'A'"'"'); print('"'"'autor, otro ámbito, lector'"'"')'
```

Salida: `autor, otro ámbito, lector`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Identidad -q
```

Resultado observado: 7 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Evalúa rev y un actor no registrado; nunca use identificadores reales.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
