# 16. Hallazgos, causa raíz, remediación y aceptación de riesgos

## Objetivos

Redactar hallazgos verificables y proporcionales, diferenciar condición/causa/consecuencia, establecer tratamiento y responsabilidades, evitar cierre sin evidencia.

## 1. Estructura de un hallazgo

Un hallazgo no es un título de herramienta. Contiene un ID, criterio, condición observada, objeto/build, alcance de evidencia y limitaciones, riesgo/impacto plausible, causa confirmada o hipótesis, recomendación, prioridad y responsable, estado y criterio de retest. La condición debe poder ser contrastada por otra persona autorizada usando fixture y método. Evitar generalizar: «B1 no devuelve la cabecera exigida en dos casos de /estado» es concreto. «La infraestructura no protege los datos» no está sustentado por el ejemplo.

| Elemento | Ejemplo PortalLab |
|---|---|
| ID | H1 |
| Criterio | C-CACHE-01 exige no-store según contrato de aula |
| Condición | T2=200 y T3=403, ambos sin no-store en B1 |
| Evidencia | E-B1-T2/E-B1-T3, prueba de contrato, entorno local |
| Causa | fixture A no aplica cabecera en rama /estado |
| Impacto | desalineación con política de no almacenamiento; no prueba alteración ni exposición real |
| Prioridad | P1 ejemplo por criterio local revisado |
| Corrección | aplicar política en respuestas de /estado del perfil |
| Retest | B2, T1,T2,T3, estado y semántica conservados |
| Límite | no examina caché intermediaria ni datos reales |

El caso es un déficit deliberado de fixture no productivo. Una cabecera no-store no garantiza comportamiento de todos los sistemas y el impacto real requeriría demostrar contexto de contenido, almacenamiento y control. No se debe afirmar que hubo fuga. Un hallazgo de configuración no confirmada lleva evidencia de incertidumbre, no un relato de impacto hipotético como hecho.

## 2. Causa raíz y controles

Diferencia: condición visible, causa técnica y causa de proceso. Condición: cabecera ausente. Causa técnica del fixture: rama no la agrega. Causa de proceso hipotética: faltaba prueba de política para denegación y éxito. No inferir causa organizacional solo a partir de una observación. Un análisis de causa raíz busca reproducir y verificar con examen, entrevistas y pruebas. Puede haber múltiples factores: defaults, versiones, precedencia, errores de rutas, ausencia de pruebas de regresión. No culpar a personas; identificar mecanismos y cambios verificables.

Tipos de tratamiento: eliminar condición, reducir impacto/exposición mediante mitigación, transferir ciertos efectos por contrato/seguro (no eliminar riesgo técnico), aceptar riesgo residual por autoridad competente. Mitigación temporal debe tener dueño, vencimiento, límites y revisión. La prioridad de corrección puede depender de oportunidad de despliegue, continuidad y dependencia; una corrección apresurada puede romper disponibilidad o seguridad. Diseñar prueba de regresión, despliegue y retorno con responsables, sin ejecutar cambios reales en aula. No reemplazar el control por ocultar alerta.

## 3. Máquina de estados de hallazgo

```mermaid
stateDiagram-v2
 [*] --> Candidato
 Candidato --> Confirmado: evidencia válida
 Confirmado --> CorreccionDeclarada: responsable y nueva versión
 CorreccionDeclarada --> Cerrado: retest concluyente independiente
 CorreccionDeclarada --> Reabierto: falla o regresión
 Reabierto --> CorreccionDeclarada: nueva versión
```

El modelo [flujo.py](codigo/flujo.py) maneja esas fases e historial de eventos inmutable. Confirmación agrega referencia; declaración exige build distinta y actor responsable; retest exige correspondencia de build y evidencia, evaluador diferente del autor, mismo control y pruebas base/negativa concluyentes. Si falta observación no cierra, conserva declarado. Si falla caso base o negativo se reabre. La independencia es una comparación de IDs sintéticos, no autenticación ni segregación real. Se conserva estado original de H1 y eventos de nuevas versiones, sin reescribir evidencia.

Estados adicionales de operación real: falso positivo, duplicado, no aplicable, riesgo aceptado, mitigado temporal, no reproducido. Exigen reglas explícitas; no están implementados en este modelo para que el flujo sea interpretable. Un hallazgo aceptado no debe mostrarse como corregido: es una decisión de riesgo con responsable, alcance, vencimiento y revisión. El riesgo persiste mientras las condiciones existan. Debe permanecer visible en reportes y métricas según política.

## 4. Especificar corrección verificable

Ejemplo bueno: «En B2, aplicar la política de cache en ambos resultados de /estado; ejecutar T1/T2/T3 con fixture LAB-13; resultado espera 200/200/403 con semántica y cabecera no-store. Preservar evidencia B1/B2 y verificar que el harness no cambió el criterio». Ejemplo malo: «arreglar seguridad». Debe haber una condición de salida medible, responsable asignado y fecha acordada conforme a criticidad. Se revisan efectos colaterales en funcionalidad y controles relacionados.

Una corrección puede reducir el impacto con un control compensatorio pero no remover la causa. Retest debe distinguir corregido, mitigado y riesgo aceptado. Si el objeto se retiró, verificar que el proceso de negocio ya no depende de él y documentar evidencia, no ejecutar prueba fuera de scope. Si el objeto cambió de identidad, nueva ficha de alcance.

## 5. Cierre, documentación y escalamiento

Un resultado indeterminado no concede cierre. Informar al dueño servicio y seguridad acciones necesarias. Ante una situación real posiblemente significativa, usar canal inmediato y procedimiento aplicable sin esperar informe. Una evaluación de aula no evidencia incidentes reales. No publicar detalles internos. Usar la [plantilla de hallazgo](plantillas/05-hallazgo.md) y [retest](plantillas/06-retest.md).

**Práctica:** [Laboratorio N](laboratorios/N-flujo.md), simula declaración B2 y tres retests: mismo control y éxito; respuesta legítima falla; evidencia insuficiente. Explica el estado y cómo preservar relaciones. [Siguiente](17-informes-metricas.md).
