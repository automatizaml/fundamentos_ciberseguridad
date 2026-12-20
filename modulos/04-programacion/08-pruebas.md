# 4.8 — Pruebas, casos negativos y regresión

[Índice](README.md) · [Anterior](07-cli-bash-powershell.md) · [Siguiente](09-git-y-entornos.md)

**Objetivo:** diseñar pruebas que comprueben decisiones y no solo ausencia de excepciones.

## De requisito a caso de prueba

Un requisito medible: «identificador coincide íntegramente con AS- seguido de tres dígitos ASCII». Una prueba positiva usa AS-001; negativas usan AS-001x, identificador numérico, campo ausente, caracteres diferentes. Una prueba de límite evalúa AS-000 si el contrato lo permite (aquí sí, pues la gramática no exige >0), criticidad 1 y 5, y 0/6 si están fuera.

Una buena prueba describe preparación, acción y aserción. El oráculo es el comportamiento esperado, definido independientemente del resultado observado. Si una prueba se escribe para aceptar cualquier salida que produce el código, no detecta defectos. No asumas que más tests equivalen automáticamente a cobertura mejor: revisa clases de equivalencia, ramas, límites y calidad de expectativas.

| Nivel | Qué verifica en el curso |
|---|---|
| Unitario | validar() rechaza valor incorrecto |
| Integración pequeña | parser + resumen sobre fixture |
| Comportamiento de CLI | código y reporte JSON según opción |
| Regresión | caso que antes fallaba vuelve a probarse tras corrección |
| Verificación manual | salida y códigos de Bash, Git local; PowerShell pendiente |

La suite de 04-G no es una garantía formal ni una auditoría de seguridad completa.

## unittest

```python
import unittest
class TestContrato(unittest.TestCase):
    def test_positivo(self):
        self.assertEqual([1, 2].count(2), 1)

    def test_negativo(self):
        with self.assertRaises(ValueError):
            int("no-numérico")
```

unittest descubre métodos test_ en clases TestCase. assertEqual comprueba igualdad; assertTrue comprueba valor verdadero (no necesariamente bool exacto), assertRaises exige tipo de excepción. Si ejecutas `python3 -m unittest discover -s tests -v`, el estado final depende del resultado global. Los tests deben ser independientes: usa setUp/addCleanup o contextos para recursos temporales. No asumas rutas o relojes de producción.

## Defecto y prueba de regresión

Si un importador convierte bool("false") a True, agrega un caso con "false" que exija False en la función correspondiente, corrige la conversión y conserva la prueba. En nuestro CSV el bool se convierte explícitamente; el conteo de aceptados no mide el índice de respaldo de forma directa, de modo que para detectar esa falla debes probar una función que exponga el campo o su efecto de negocio. No basta contar filas.

Otro ejemplo: si se modifica el patrón para buscar coincidencia parcial, la prueba de sufijo debe fallar. En una copia local, cambia fullmatch por search únicamente para observar una regresión, ejecuta la prueba y restaura el patrón. No despliegues ese cambio. La evidencia incluye el error esperado, corrección y repetición exitosa.

## Pruebas negativas de bytes

El socket local permite enviar una cabecera que declara 129 bytes (máximo 128): el receptor debe rechazar antes de solicitar carga. Otro caso declara 3 bytes y entrega 1 antes de cerrar; debe obtener EOFError. Dos llamadas sendall no garantizan dos recv del otro extremo; la prueba de fragmentos demuestra la reconstrucción del mensaje, no prueba cómo la red segmentó efectivamente. Un timeout reduce bloqueo por operación; no se probó una carga concurrente ni un plazo global.

**Práctica:** [04-G](laboratorios/04G-pruebas.md). Ejecuta la suite, elige casos positivos y negativos, genera un fallo en copia propia y agrega prueba pertinente. Documenta también plataformas no probadas.

**Fuentes:** R38, R33 y R39.
