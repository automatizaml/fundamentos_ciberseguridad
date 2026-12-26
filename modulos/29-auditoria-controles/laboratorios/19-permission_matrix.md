# Laboratorio 19. Derechos efectivos esperados

**Objetivo:** Over/under y cobertura. [Lección](../23-iam.md) · [Código](../codigo/controles.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py permission_matrix
~~~

Resultado observado:
~~~json
{
  "coverage": "COMPLETE_MODEL",
  "over": [
    "b:read"
  ],
  "under": []
}
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Permission.*'
~~~
4 pruebas aprobadas; revisa entradas/aserciones:
- `test_over` — documenta expected e interpretación.
- `test_under` — documenta expected e interpretación.
- `test_gap` — documenta expected e interpretación.
- `test_type` — documenta expected e interpretación.

## Paso 3
Agregar permiso excesivo y quitar caso de muestra. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No IAM/RLS real. No declarar hallazgo real o certificación a partir de modelo.
