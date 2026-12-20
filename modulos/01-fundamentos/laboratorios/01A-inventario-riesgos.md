# Laboratorio 01-A — Del inventario a un registro de riesgos

[Inicio del módulo](../README.md) · [Siguiente laboratorio](01B-integridad.md)

**Duración estimada:** 90–120 minutos. **Modalidad:** escritorio. **Alcance:** datos sintéticos del repositorio. No se usa la red ni se escanean equipos.

## Objetivos

- Identificar activos y dependencias.
- Formular al menos tres escenarios de riesgo y ordenarlos.
- Proponer controles verificables y responsables.
- Explicar qué evidencia falta para validar la evaluación.

## Requisitos

Editor, hoja de cálculo opcional, papel o un editor Markdown. Archivos: [inventario de ejemplo](../datos/inventario-ejemplo.csv) y [plantilla de riesgos](../datos/riesgos-plantilla.csv). Trabaja en una copia de la plantilla y no modifiques los datos fuente.

## Paso 1 — Entender el inventario

Abre el CSV en un editor o en Excel/LibreOffice. Si tu separador regional es punto y coma, importa el CSV indicando coma y codificación UTF-8. Cada registro tiene un ID. Sigue la dependencia A01 → A02/A03 → A04. ¿Qué ocurre si A04 falla? ¿Qué sucede si A03 está disponible pero A02 no contiene la relación entre documento y trabajador?

Resultado esperado: seis activos identificados, con dueño, clasificación y dependencia. A04 es una dependencia común: una falla puede afectar varios activos. A06 es un activo por derecho propio.

## Paso 2 — Flujo y límites de confianza

Traza un esquema de trabajador, portal, almacenamiento, base de datos, identidades de servicio y registro. Para cada flujo responde:
- ¿Qué dato viaja y en qué dirección?
- ¿Qué sujeto llama a qué recurso?
- ¿Qué permiso se debería verificar?
- ¿Qué registro, sin datos sensibles, permitiría investigar?

No hace falta construir servidores. Este ejercicio valida el análisis del diseño, no la configuración efectiva.

## Paso 3 — Formular los riesgos

Utiliza la estructura: «Si [amenaza] actúa o se produce [condición] a causa de [debilidad/exposición], entonces [activo] puede sufrir [consecuencia]». Evalúa CIA.

Ejemplo de primera fila:

| Campo | Valor |
|---|---|
| Activo | A03 |
| Escenario | Si un trabajador consulta un documento ajeno y el portal solo comprueba sesión existente, podría divulgar documentos de otros trabajadores |
| Amenaza | Uso indebido por cuenta autenticada |
| Debilidad | Autorización insuficiente por documento |
| Impacto | 5 (material de carácter restringido; supuesto del ejercicio) |
| Probabilidad | 4 (control de propiedad no implementado; supuesto del ejercicio) |

Completa otras dos filas con pérdida de respaldo y falta de trazabilidad.

## Paso 4 — Priorizar

Usa la escala de [lección 1.3](../03-activos-amenazas-riesgo.md). Calcula el puntaje P × I para las tres filas y clasifica 1–4 bajo, 5–9 moderado, 10–15 alto y 16–25 crítico. En Excel basta con multiplicar las columnas de impacto y probabilidad; en el CSV corresponden a F y G (por ejemplo, en H2 escribe `=F2*G2` en una hoja de cálculo, y exporta el valor al guardar el CSV). Justifica cada valor y separa observaciones de supuestos.

Resultado esperado para la primera fila: 20, crítico. Tus otras puntuaciones pueden diferir si las explicas.

## Paso 5 — Diseñar evidencia

Para cada control propuesto escribe una prueba. No te conformes con «activar seguridad». Ejemplo para R01: escenario positivo (persona autorizada recibe su documento), escenario negativo (persona no autorizada recibe un rechazo), registro esperado (identificador de operación y decisión, sin contenido del documento). La prueba se diseñó aquí pero no se ejecuta hasta disponer de una implementación de laboratorio.

Para R02, propón restauración de una copia en ubicación de prueba y comparación con referencia. Para R03, propone generación y revisión de eventos sintéticos.

## Paso 6 — Informe

Entrega: inventario anotado, diagrama propio, mínimo tres riesgos evaluados, medidas con responsable y evidencia por cada riesgo. Señala toda hipótesis pendiente.

## Criterios y recuperación

- 25 % activos y dependencias bien identificados.
- 25 % escenarios causales y CIA.
- 25 % puntajes trazables y supuestos explícitos.
- 25 % controles medibles y responsables.

No hubo cambios de infraestructura. Conserva las copias de trabajo o elimínalas fuera de los archivos de fuente. Las respuestas sugeridas están en [soluciones](../soluciones.md); son modelos, no una única respuesta válida.
