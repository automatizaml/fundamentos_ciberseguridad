# Laboratorio 10-I — Presupuesto de nonce y reinicios

[Índice](../README.md) · [Teoría](../10-nonces.md) · [Programa](../codigo/nonce.py)

**Objetivo medible:** simular unicidad de contador, desbordamiento y colisiones aleatorias.

## Alcance y preparación

Ejecutar desde la raíz del módulo, en Python 3.12 y entorno local aislado con biblioteca cryptography 50.0.0 disponible. Datos exclusivamente sintéticos, sin red ni uso de sistemas reales. El contador emite bytes simbólicos, nunca se pasa a un cifrador. Instancias con mismo prefijo muestran repetición, no hacer cifrado repetido. Analiza snapshot.

## Paso 1: programa y predicción

```bash
python3 -B codigo/nonce.py
```

Lee primero el código. Localiza entradas, invariantes, salida y situaciones de error; predice resultado de los cálculos antes de consultar salida. El programa no accede a archivos del host ni a servicios externos. Si falla importación, comprueba entorno y dependencia, no deshabilites validaciones.

## Paso 2: comprobación reproducible

Desde la carpeta del módulo, ejecuta el bloque en una sesión Python con `codigo` en PYTHONPATH (o guarda temporalmente fuera de producción y ejecuta con dicho PYTHONPATH).

```python
from nonce import Counter,collision_estimate
c=Counter(b'PUBLICO1',3)
items=[c.issue() for _ in range(3)]
assert len(set(items))==3
assert Counter(b'PUBLICO1').issue()==items[0]
try: c.issue()
except OverflowError: print('limite rechazado')
else: raise AssertionError('limite')
for q in (10**3,10**6,10**9):
    print(q,collision_estimate(q))
```

## Paso 3: interpretación y extensión

**Resultado esperado:** Probabilidad aproximada 6,3e−24, 6,3e−18, 6,31e−12 respectivamente. Reinicio repite primero.

Propón reserva durable de rangos o DEK única por objeto; indica riesgo cuando se restaura copia antigua.

## Evidencia y recuperación

Registra comando, versión, resultado de asserts, una modificación controlada con datos de aula, interpretación del rechazo y limitación del modelo. Si falla, vuelve al vector original, verifica parámetros y añade un caso mínimo a tu copia de tests. No mostrar claves, verificadores de contraseña, secretos de intercambio o datos de otra persona; los valores hex específicamente publicados en los vectores son públicos. Cierra el intérprete al terminar; todos los cambios del programa son efímeros en memoria. Una suite exitosa no certifica seguridad.

**Criterio de logro:** ejecución correcta, explicación del mecanismo y al menos un caso de límite/fallo correctamente previsto.
