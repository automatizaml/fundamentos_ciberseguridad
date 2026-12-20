# 06. Diseño de un plan de pruebas: controles, oráculos y cobertura

## Objetivos

Convertir un requisito en casos reproducibles, definir estados, construir matriz con denominadores estables y distinguir recobertura de tasa de aprobación. Consultar módulo 04 para programación y aserciones.

## 1. Anatomía de un caso

| Campo | Ejemplo |
|---|---|
| ID | T-AUTH-02 |
| Requisito interno | C-AUTH-01 |
| Asset y build | bd-lab / B1 |
| Precondiciones | fixture tiene LAB-A, LAB-B, D1 en ambos; snapshot inicial |
| Actor y operación | rol de aula LAB-A modifica su D1 mediante función aprobada |
| Esperado | exactamente una fila propia cambia, LAB-B permanece igual |
| Evidencia | conteo y comparación booleana, build, resultado, versión de prueba |
| Resultado | pendiente hasta examinar |
| Limpieza | cerrar SQLite en memoria, regenerar fixture |
| Retest | mismo control, build nueva aprobada, casos base y negativo |

El caso no debe ejecutar una operación cuyo impacto no se conoce. Por cada control se consideran casos positivos (uso legítimo debe funcionar), negativos (condición no permitida debe rechazarse de forma segura), límites (instante de expiración, valor máximo autorizado) y errores de infraestructura (fixture ausente, timeout). En sistemas transaccionales, la observación incluye el efecto a nivel de datos, no solo la interfaz.

## 2. Particiones y modelos

Una partición de equivalencia agrupa entradas que deberían producir el mismo comportamiento según especificación. Selecciona representantes de cada clase. Para ventana semiabierta [a,b), tres clases: antes, dentro, a partir de b; además zona ausente o reloj inválido. Para roles: permitido, no permitido y no asignado; para recursos: propio, otro tenant sintético, inexistente; para versión: vigente, antigua.

Un producto cartesiano completo puede ser inviable. Usa matriz de decisión (por ejemplo 2 condiciones binarias, 4 combinaciones), análisis de fronteras y pruebas de propiedades; combinar por pares reduce ciertas combinaciones, pero no cubre interacciones de tres o más factores. Documenta qué combinaciones omitiste y por qué. No marcar un caso «no aplica» para inflar cobertura.

Un requisito de autorización se puede modelar como predicado P(actor, acción, tenant, recurso, estado). Si alguno requerido no está disponible, el valor no debe inferirse como permitido. La especificación de los casos no puede depender únicamente de la implementación; si duplicas el mismo error del código evaluado en el oráculo, puedes obtener falsos positivos de aprobación. El evaluador compara con requisito y efectos independientes.

## 3. Semántica de estados

- PASA: se observa lo esperado bajo precondiciones, con evidencia.
- FALLA: se observa desviación comprobable con precondiciones válidas.
- INDETERMINADO: no se puede concluir (respuesta 5xx, falta evidencia, fixture erróneo).
- BLOQUEADO: prohibido por alcance o preflight; no ejecutar.
- PENDIENTE: no evaluado todavía o resultado obsoleto para el build actual.
- NO APLICA: decisión previa justificada de criterio, no una salida de herramienta.

Un estado indeterminado no es un hallazgo confirmado ni aprobación. Puede originar un ticket de investigación. El estado FALLA de un requisito es una desviación observada; después de validar causa y contexto se decide si corresponde un hallazgo. Una ejecución también puede dejar varias observaciones para un solo defecto.

## 4. Fórmulas de cobertura

Sea A número de casos aplicables, P que pasan, F que fallan, I indeterminados, B bloqueados y Q pendientes. Entonces A = P+F+I+B+Q. Cobertura concluyente C = (P+F)/A. Tasa de aprobación de casos concluyentes T = P/(P+F). Si los denominadores son 0 se reporta N/D, no 100%.

Ejemplo: 30 planificados, 2 no aplican; P=14, F=4, I=3, B=2, Q=5. A=28, C=18/28=64,29%; T=14/18=77,78%. No multiplicar T por C y afirmar «seguridad 50%», porque no existe esa unidad. El número de hallazgos tampoco equivale a F: varios casos pueden compartir causa.

Con pesos w_i positivos fijados antes de la evaluación: C_p = suma de pesos de casos concluyentes / suma de pesos de aplicables. Se utiliza para reflejar la distribución de profundidad acordada, no para reemplazar muestras ni estimar probabilidad de ataque.

## 5. Trazabilidad y versión

La matriz [matriz.py](codigo/matriz.py) rechaza IDs duplicados, resultados ajenos y conclusiones sin referencia de evidencia. Descuenta no aplicables del denominador; una observación de build B1 se vuelve pendiente para B2. La referencia no garantiza existencia ni autenticidad del objeto: se debe comprobar contra manifiesto y metadatos. En la práctica integrada se vincula con evidencia y hallazgo.

```mermaid
flowchart LR
 R[Requisito] --> C[Caso versionado]
 C --> O[Observación]
 O --> E[Evidencia identificada]
 E --> S[Estado limitado]
 S --> H[Hallazgo validado]
 H --> T[Retest]
```

Revisar [plantilla de matriz](plantillas/02-matriz.csv) y [ficha de prueba](plantillas/03-caso.md). El CSV es un ejemplo de datos sintéticos; no es importador de inventarios reales.

**Práctica:** [Laboratorio D](laboratorios/D-matriz.md). Repite el ejemplo agregando un caso de peso 4 bloqueado y otro no aplicable. Calcula cobertura antes y después. Explica por qué una corrección de B2 invalida inferencias de B1 sin borrar su evidencia.

**Referencias:** R192–R195. [Siguiente](07-muestreo.md).
