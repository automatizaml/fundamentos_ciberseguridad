# 04-G — Pruebas unitarias y regresión controlada

[Índice](../README.md) · [Teoría](../08-pruebas.md) · [Suite](../tests/test_laboratorios.py)

**Tiempo:** 60–90 min. **Alcance:** código y fixtures del módulo, sin terceros. Python unittest estándar.

```bash
python3 -m unittest discover -s tests -v
```

Resultado verificado: 34 pruebas, OK. Clases: Inventario (7), Log (7), CSV (5), Integridad (5), Mensajes (6), CLI (4). Cada clase prueba propiedades distintas, no hay red externa.

## Comprender una prueba

```python
with self.assertRaises(ValueError):
    registro(self.BASE + " basura")
```

La expectativa no es que el programa termine comoquiera; debe lanzar ValueError específicamente. Si la función acepta el sufijo, la prueba falla. Una suite que solo ejecutara el programa sin comprobar los resultados no detectaría ese defecto. Los temporales y sockets se cierran con cleanup/contextos; no se depende del dato de otro test.

## Provocar y corregir regresión en una copia

Copia únicamente el directorio del módulo (sin __pycache__ ni archivos .pyc) a una carpeta de ensayo nueva mediante herramientas de archivo de tu plataforma. En esa copia (no en el repo), cambia `PATRON.fullmatch(linea)` por `PATRON.search(linea)` en lector_logs.py. Desde copia ejecuta:

```bash
python3 -B -m unittest discover -s tests -k test_sufijo -v
```

Resultado esperado: falla, pues la coincidencia parcial admite texto extra. Restituye fullmatch y repite prueba/suite completa. Registra salida y estado. Esta modificación deliberada es puramente local y debe descartarse; no la confirmes en Git, ni la uses en entornos productivos.

## Añadir prueba

Escoge una propiedad no repetida: texto de exactamente máximo de bytes en mensajes, inventario de 101 elementos, comparación de hash en 512/513 bytes o CSV de cabecera sintácticamente incorrecta. Predice resultado, implementa prueba en copia y ejecuta. No edites expectativas para que siempre pase. Distingue caso de prueba local y comportamiento en Windows no verificado.

**Evidencia:** reporte base, fallo de regresión en copia, corrección, prueba nueva. Si el fallo no se reproduce, comprueba directorio/modulo importado y patrón exacto. No cambies permisos ni software del SO. Descarta copia de forma controlada.
