# Laboratorio 10-B — Manifiesto de documentos

[Índice](../README.md) · [Teoría](../04-integridad.md) · [Programa](../codigo/integridad.py)

**Objetivo medible:** comprobar cambios, faltantes y añadidos sobre documentos ficticios.

## Alcance y preparación

Ejecutar desde la raíz del módulo, en Python 3.12 y entorno local aislado con biblioteca cryptography 50.0.0 disponible. Datos exclusivamente sintéticos, sin red ni uso de sistemas reales. No abrir rutas de archivos de la empresa. Añade un objeto y renombra otro; intenta id ../x; registra solo identificadores de aula.

## Paso 1: programa y predicción

```bash
python3 -B codigo/integridad.py
```

Lee primero el código. Localiza entradas, invariantes, salida y situaciones de error; predice resultado de los cálculos antes de consultar salida. El programa no accede a archivos del host ni a servicios externos. Si falla importación, comprueba entorno y dependencia, no deshabilites validaciones.

## Paso 2: comprobación reproducible

Desde la carpeta del módulo, ejecuta el bloque en una sesión Python con `codigo` en PYTHONPATH (o guarda temporalmente fuera de producción y ejecuta con dicho PYTHONPATH).

```python
from integridad import manifest,verify,digest_stream
from io import BytesIO
data={'A':b'contrato ficticio','B':b'anexo ficticio'}
m=manifest(data)
assert verify(m,data)==[]
assert verify(m,{'A':b'cambio','C':b'nuevo'})==['A','B','C']
assert digest_stream(BytesIO(b'abc'),1)==digest_stream(BytesIO(b'abc'),3)
try: manifest({'../x':b'a'})
except ValueError: print('id rechazado')
else: raise AssertionError('id')
print('cambios detectados: A B C')
```

## Paso 3: interpretación y extensión

**Resultado esperado:** A modificado, B faltante, C añadido. Id de ruta rechazado.

Explica cómo proteger el manifiesto contra reemplazo conjunto con objetos. Dibuja puntos de confianza.

## Evidencia y recuperación

Registra comando, versión, resultado de asserts, una modificación controlada con datos de aula, interpretación del rechazo y limitación del modelo. Si falla, vuelve al vector original, verifica parámetros y añade un caso mínimo a tu copia de tests. No mostrar claves, verificadores de contraseña, secretos de intercambio o datos de otra persona; los valores hex específicamente publicados en los vectores son públicos. Cierra el intérprete al terminar; todos los cambios del programa son efímeros en memoria. Una suite exitosa no certifica seguridad.

**Criterio de logro:** ejecución correcta, explicación del mecanismo y al menos un caso de límite/fallo correctamente previsto.
