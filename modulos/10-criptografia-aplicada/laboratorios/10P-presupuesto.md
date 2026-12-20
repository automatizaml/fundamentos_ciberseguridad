# Laboratorio 10-P — Capacidad de cifrado y recursos SaaS

[Índice](../README.md) · [Teoría](../16-operacion-saas.md) · [Programa](../codigo/presupuesto.py)

**Objetivo medible:** estimar sobrecarga, operaciones KMS, límite por clave y concurrencia KDF.

## Alcance y preparación

Ejecutar desde la raíz del módulo, en Python 3.12 y entorno local aislado con biblioteca cryptography 50.0.0 disponible. Datos exclusivamente sintéticos, sin red ni uso de sistemas reales. Cálculos hipotéticos no benchmark. Usa únicamente cifras ficticias. No modificar servidor ni ejecutar carga paralela; estima capacidad y deja margen para app.

## Paso 1: programa y predicción

```bash
python3 -B codigo/presupuesto.py
```

Lee primero el código. Localiza entradas, invariantes, salida y situaciones de error; predice resultado de los cálculos antes de consultar salida. El programa no accede a archivos del host ni a servicios externos. Si falla importación, comprueba entorno y dependencia, no deshabilites validaciones.

## Paso 2: comprobación reproducible

Desde la carpeta del módulo, ejecuta el bloque en una sesión Python con `codigo` en PYTHONPATH (o guarda temporalmente fuera de producción y ejecuta con dicho PYTHONPATH).

```python
from presupuesto import envelope_size,memory_slots,seconds_to_budget,kms_calls
assert envelope_size(100,False)==128
assert envelope_size(100,False,True)==172
assert envelope_size(100,True)==168
assert memory_slots(1024,512,65536)==8
assert seconds_to_budget(1000,10**8)==100000
assert kms_calls(1000,3000,100)==4200
print('8 ranuras teoricas, 100000 segundos, 4200 llamadas')
```

## Paso 3: interpretación y extensión

**Resultado esperado:** 8 ranuras teóricas; 100000 s = 27,78 horas; 4200 llamadas bajo hipótesis.

Entrega hoja de decisión para un SaaS con 10.000 documentos, tasa de escritura/lectura, coste memoria, rotación y límite de tamaño. Qué deberá medirse realmente.

## Evidencia y recuperación

Registra comando, versión, resultado de asserts, una modificación controlada con datos de aula, interpretación del rechazo y limitación del modelo. Si falla, vuelve al vector original, verifica parámetros y añade un caso mínimo a tu copia de tests. No mostrar claves, verificadores de contraseña, secretos de intercambio o datos de otra persona; los valores hex específicamente publicados en los vectores son públicos. Cierra el intérprete al terminar; todos los cambios del programa son efímeros en memoria. Una suite exitosa no certifica seguridad.

**Criterio de logro:** ejecución correcta, explicación del mecanismo y al menos un caso de límite/fallo correctamente previsto.
