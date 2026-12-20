# 04. Metodologías y ciclo de evaluación: NIST, OWASP y trazabilidad

## Objetivos

Seleccionar un proceso proporcional, asignar roles y entregables por fase, versionar criterios y vincular cada procedimiento con evidencia. Los marcos no reemplazan autorización ni una prueba diseñada correctamente.

## 1. NIST SP 800-115

La guía técnica de 2008 sigue siendo una base metodológica para organizar la evaluación, no un catálogo vigente de todas las tecnologías modernas. Su utilidad es la disciplina: planificar un examen con restricciones, llevarlo a cabo, analizar resultados y proponer mitigaciones. El curso adapta esa lógica a sistemas SaaS, APIs, virtualización y datos por tenant. No reproducimos actividades de intrusión; los procedimientos aquí son de verificación de controles en el laboratorio.

Una planificación sólida tiene objeto, objetivos, evaluación previa de impacto, métodos, criterios y responsables. La realización debe documentar lo que efectivamente se probó, registrar desviaciones y preservar evidencia. El análisis combina profundidad técnica, contexto y correcciones. El cierre incluye limpieza, comunicación y seguimiento; no se reduce a entregar un PDF.

## 2. NIST SP 800-53A Rev. 5

Los procedimientos de evaluación de controles se adaptan al contexto y al nivel de aseguramiento requerido. Su edición de enero de 2022 tiene actualización menor 5.2.0 publicada en agosto de 2025. Identifica métodos de examen, entrevista y prueba, y objetos tales como especificaciones, mecanismos, actividades y personas. Puedes usar estos conceptos sin afirmar que el curso cumple un conjunto de controles federales completo.

Ejemplo: control interno C-AUTH-01, «las operaciones documentales respetan la pertenencia empresarial». Examen: revisar el contrato y diagrama del control; entrevista: identificar cuándo se revocan roles y quién verifica altas/bajas; prueba: dos fixtures positivos y negativos con cambio persistente medible. La entrevista orienta dónde buscar evidencia, no sustituye la ejecución. El examen verifica configuración declarada, pero la ejecución puede usar otra.

Profundidad = intensidad y rigor del examen; cobertura = amplitud de objetos y casos. Un control crítico puede requerir profundidad alta y cobertura por estratos. No siempre es viable la máxima profundidad sobre todos; la selección se justifica, y no evaluado no significa aprobado.

## 3. OWASP para aplicaciones web

ASVS 5.0.0 (mayo de 2025) es un conjunto de requisitos para evaluar diseño, implementación y verificación; sus niveles permiten ajustar expectativas a necesidades. WSTG v4.2 es la revisión estable consultada, mientras se desarrolla 5.0. La numeración puede cambiar según versión: conservar enlace versionado, capítulo/ID exacto cuando se adopte y contexto. No afirmar conformidad ASVS solo por comprobar un caso.

Usaremos identificadores internos originales C-AUTH-01, C-LOG-01, C-CACHE-01; se mapean conceptualmente a familias de autorización, auditoría y protección de datos. Los requisitos oficiales se consultan en sus textos, no se inventan numeraciones. Una matriz de trazabilidad puede mapear un requisito a múltiples controles y pruebas; una prueba puede respaldar más de un requisito, pero identifica evidencia y alcance sin duplicar hallazgos.

| Fase | Entrada | Salida | Aprobación |
|---|---|---|---|
| Inicio | objetivo y riesgo | alcance/RoE v1 | titulares y seguridad |
| Diseño | alcance, arquitectura, criterio | hipótesis, casos y preflight | revisor técnico |
| Ejecución | fixtures y casos vigentes | resultados y evidencias | control continuo |
| Análisis | observaciones, versiones | hallazgos y limitaciones | revisor independiente |
| Tratamiento | causas, contexto, recursos | plan de remediación | dueño del riesgo |
| Retest | corrección y nueva versión | estado y regresión | evaluador autorizado |
| Cierre | expediente completo | informe y transferencia | responsables |

## 4. Metodología de caja negra, gris y blanca

Estos términos describen disponibilidad de información, no licencia de acción. Caja negra autorizada: conocimiento limitado acordado, riesgo de resultados indeterminados. Caja gris: documentación parcial, roles de prueba; facilita contrastar expectativas. Caja blanca: código/configuración y acceso al diseño con restricciones; ayuda a identificar causas, pero puede sobrestimar el despliegue efectivo. No se trata de dificultad o profesionalismo, sino de objetivos.

En PortalLab usamos caja blanca de aula para saber el estado de fixtures, más prueba de caja gris de una interfaz propia. Comparamos los resultados para enseñar triangulación. Un caso puede ser de caja blanca al inspeccionar valores y caja gris al observar protocolo; las evidencias no son intercambiables.

## 5. Independencia y RACI

| Actividad | Dueño servicio | Seguridad | Evaluador | Desarrollo | Operaciones |
|---|---|---|---|---|---|
| Alcance | A | R/C | C | C | C |
| Diseñar prueba | C | A | R | C | C |
| Ejecutar y parar | I | A | R | I | C |
| Corregir | A | C | C | R | R/C |
| Retest | I | A | R distinto del ejecutor de la corrección | C | C |
| Aceptar riesgo | A (según atribución) | C | I | I | C |

R realiza, A responde por la decisión, C consultado, I informado; definir uno A por actividad y separar funciones. En una pyme una persona puede desempeñar roles múltiples, pero no fingir que existe independencia cuando no la hay. Puede requerirse revisión externa proporcional al riesgo. No usar la herramienta que genera hallazgos como único juez de su corrección.

## 6. Cadencia y trazabilidad

Un plan registra fecha, responsable, requisito, asset, build, método, fixture, versión de prueba, expectativa, origen de evidencia, estado y revisión. El mismo identificador de caso debe reaparecer en informe y retest; si cambian semántica o criterio, se crea revisión y conserva relación. No mezclar observaciones de builds distintas en una tasa de eficacia actual.

**Ejercicio.** Diseña la secuencia de documentos de una evaluación de configuración de portal ficticio. Para cada fase, establece un criterio de salida: no avanzar si RoE incompleta, fixture no validado o evidencia sin build. Asocia un examen, una entrevista y una prueba al control de caché.

**Referencias:** R192–R195 en [referencias](../../docs/referencias.md). [Siguiente](05-activos-flujos.md).
