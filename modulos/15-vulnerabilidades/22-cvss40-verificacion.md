# 15.22 — Ingeniería de verificación de cálculos de seguridad

[Índice](README.md) · [Laboratorio S](laboratorios/S-contraste.md)

## Qué significa verificar el resultado

Un programa puede aceptar vectores válidos y producir números plausibles, pero tener errores sistemáticos al interpretar los valores por defecto, agrupar clases, buscar vecinos o redondear. Sin oráculo externo, demostrar únicamente que un resultado está entre 0 y 10 no basta.

Se usa una implementación original Python con tres tablas de referencia, y se contrasta con la implementación JavaScript publicada por FIRST de la revisión fijada en R254. Esto verifica compatibilidad con esa revisión, no independencia total: ambos comparten los datos de puntuación. La prueba no verifica cómo FIRST obtuvo los juicios de severidad, ni demuestra que toda puntuación refleja el riesgo de una empresa.

## Capas de validación

1. Pruebas unitarias sin dependencias externas: orden estricto, métricas efectivas, clasificación, selección de máximo, vecino y denominador, redondeo, tratamiento sin impacto, rechazo de bytes inesperados. Incluye modelos mínimos que permiten aislar una fórmula y probar el resultado a mano.
2. Casos de regresión de referencia: 23 vectores y MacroVector/score esperados en [fixture](fixtures/cvss40_referencia.json). Incluyen tres ejemplos equivalentes de FIRST FAQ con score 8.7, cambios de amenaza, requisitos, safety, métricas modificadas, caso sin impacto y una frontera decimal. Comparar tanto puntuación como clase.
3. Enumeración exhaustiva de métricas base: AV admite 4 valores; AC y AT, 2 cada una; PR y UI, 3 cada una; seis impactos, 3 cada uno. El espacio base contiene 4×2×2×3×3×3⁶ = 104.976 vectores. No se omiten combinaciones que tengan impacto nulo.
4. Muestreo contextual pseudorrandom reproducible: 12.000 vectores; semilla 415; se elige uniformemente cada categoría base y se añade cada campo opcional de amenaza, ambiente y suplemental con probabilidad 0.6; si se añade, se elige un valor del dominio, incluido X. No es una muestra de vulnerabilidades reales ni distribución epidemiológica de ataques.
5. Los 22 casos diseñados preceden a la enumeración. El caso adicional de frontera ya se encuentra en el espacio base, por lo que no se vuelve a contar en esta ejecución.

## Resultados observados

| Conjunto | Comparaciones | MacroVector y score compatibles |
|---|---:|---:|
| Combinaciones CVSS-B exhaustivas | 104.976 | 104.976 |
| Muestra con métricas opcionales | 12.000 | 12.000 |
| Casos diseñados | 22 | 22 |
| Total | 116.998 | 116.998 |

La ruta Decimal mostró 561 discrepancias de 0.1 respecto del score binario de referencia (522 base y 39 de la muestra contextual), aproximadamente 0.48 % de las comparaciones. En todas, la ruta decimal produjo una décima más. No hubo discrepancias de MacroVector. La ruta compatible produjo cero discrepancias observadas. Fecha: 20-12-2026; Python 3.12.16, Node.js 24.24.0; revisión indicada en R254. No se enumeraron todas las combinaciones de las métricas opcionales.

## Una regresión de frontera

```text
CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:P/VC:H/VI:L/VA:N/SC:H/SI:H/SA:H
```

MacroVector 101100; valor decimal previo 8.55, score_decimal 8.6, score de referencia 8.5. El resultado demuestra una propiedad de la aritmética de la revisión probada; no permite concluir que FIRST tenga una vulnerabilidad ni que deba modificarse una puntuación de terceros.

El adaptador [cvss40_contraste.py](codigo/cvss40_contraste.py) genera los vectores, ejecuta únicamente los cuatro archivos exactos de la referencia local en un contexto Node aislado de las variables del programa anfitrión y compara en secuencia. Verifica sus identidades antes de ejecutarlos; el contexto vm por sí solo no es una frontera de seguridad frente a código no confiable. El cálculo normal y la comparación de 23 casos no ejecutan código externo. Para el contraste masivo, usa un entorno de aula prescindible sin datos ni credenciales reales, sin red y con permisos mínimos. No usar archivos de otra revisión. La prueba usa espacio temporal (decenas de MB) y se limpia al terminar.

## Qué cambiar cuando evoluciona la referencia

Una actualización requiere revisar licencia, procedencia y diferencias de código/datos; actualizar los hashes conscientes del cambio; regenerar oráculos mediante el código de referencia revisado; repetir la enumeración y conservar las discrepancias antes de sustituir resultados históricos. Validar que el cambio de score se debe a métricas, algoritmo o aritmética. Nunca presentar una migración automática como clasificación de riesgo validada.

Un expediente de cálculo profesional distingue vector original y efectivo, score, nomenclatura, fecha, calculador, revisión, contexto, fuente de métrica y decisión de tratamiento. Si el cálculo forma parte de un SaaS multitenant, conservar metadatos de versión por registro permite reproducir un informe anterior sin alterar puntuaciones de otros clientes. No transmitir vectores que describan condiciones confidenciales a terceros sin autorización.

## Preguntas de control

- ¿Por qué una coincidencia total de scores sin coincidencia de MacroVectors no sería suficiente?
- ¿Por qué los 12.000 vectores no garantizan cobertura de todo el producto cartesiano contextual?
- ¿Por qué una regresión con valores esperados de la misma implementación que se prueba sería circular?
- ¿En qué condiciones una actualización del calculador exige recalcular, y cómo conservarías la procedencia histórica?
