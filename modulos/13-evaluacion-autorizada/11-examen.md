# 11. Examen de configuración, entrevistas y triangulación

## Objetivos

Distinguir configuración declarada de efectiva, investigar evidencia contradictoria, definir una prueba de examen que no cambie infraestructura, decidir cuándo se requiere comprobación conductual.

## 1. Cuatro capas de configuración

1. Especificación: requisito aprobado, por ejemplo «caché de datos reservados deshabilitada según el perfil».
2. Fuente declarativa: configuración versionada, variables previstas, IaC u opciones del servicio.
3. Configuración efectiva: valor tras aplicar precedencia, defaults, includes, variables y inicialización.
4. Conducta medida: respuesta y efecto observable del proceso en ejecución.

Un archivo puede decir debug=false mientras el proceso aplica otra variable, o un cambio de configuración aún no se ha recargado. Una inspección de repositorio no prueba despliegue; un servicio con build diferente puede tener otra conducta. A su vez, comportamiento observado en un caso no demuestra todos los valores efectivos. Para controles críticos combinar varias fuentes y documentar discrepancias.

No ejecutar comandos que expongan valores de entornos reales, privadas, tokens o configuraciones con datos de terceros. En este módulo solo examinamos fixtures creados en código. Los catálogos de módulos anteriores incluyen comandos locales de inventario con límites; no son permiso para usarlos contra otros activos.

## 2. Verificación tipada

El criterio interno R1: debug es booleano False. Un JSON con valor textual "false" no es lo mismo que booleano; en Python bool("false") es True. Comparar sin tipos puede ocultar error: False == 0 en Python, pero una política puede exigir exactamente booleano. Los enteros pueden tener rangos y unidades. Un valor 10 es distinto de "10"; un valor ausente es desconocido, no es necesariamente el default deseado. El default se debe obtener del componente y versión específica si aplica, no asumirlo.

[configuracion.py](codigo/configuracion.py) toma una lista de reglas y un diccionario observado sintético. Compara tipo exacto y valor, marca indeterminado si falta o None. La precisión es intencional: un perfil puede aceptar varios valores o rangos, pero se requieren reglas explícitas. No tratar todos los tipos o defaults de aplicaciones reales del mismo modo. El código no carga rutas ni variables del entorno.

| Regla | Declarada | Efectiva observada | Estado del examen |
|---|---|---|---|
| debug=False | false | False (bool) | pasa |
| max_sesiones=10 | 10 | "10" (str) | falla bajo perfil |
| registro=True | true | no disponible | indeterminado |
| debug=False | false | 0 (int) | falla por tipo |

Los resultados del examen describen cumplimiento del perfil, no necesariamente gravedad de una vulnerabilidad. Un mismatch de tipo puede ser legítimamente convertido por un parser documentado; entonces la regla debe referirse al valor efectivo después de parsing y el fixture ajustarse con evidencia. No modificar criterio después de ver un fallo para mejorar tasa.

## 3. Entrevista orientada a evidencia

Preguntas precisas: ¿quién aprueba cambios? ¿qué aplicación lee el archivo? ¿cuándo se aplica? ¿cómo se confirma build? ¿qué registro evidencia la configuración efectiva? ¿qué ocurre con una falla? Evitar pedir credenciales o datos personales. No convertir respuesta verbal en certeza técnica. Documentar rol, fecha, alcance, mensaje no sensible, limitación y evidencia a obtener.

Ejemplo: desarrollador dice que el control de caché está configurado. Examen ve commit que lo define. Prueba HTTP propia muestra ausencia de cabecera bajo B1. Hipótesis: código no se aplica a una rama de respuesta, o fixture corresponde a versión anterior. No afirmar automáticamente cuál, revisar la configuración efectiva y alcance. El hallazgo puede ser «B1 no produce la cabecera exigida en casos T2/T3», no «el proveedor nunca protege datos».

## 4. Triangulación

| Fuente | Fortalezas | Limitación |
|---|---|---|
| Documento | criterio y responsabilidad | puede estar obsoleto |
| Código/config declarada | intención y diseño | no prueba runtime |
| Estado efectivo | versión y valores concretos | no prueba todas las rutas |
| Prueba | comportamiento de un caso | cobertura limitada |
| Entrevista | contexto y proceso | memoria, sesgo y falta de independencia |
| Registro | eventos y secuencia | falta de observabilidad o manipulación |

Si las fuentes coinciden, aumenta confianza para el alcance, no prueba universal. Si difieren, conservar ambas. A una ausencia de evidencia es incorrecto asignar «control no existe» sin comprobar que la fuente era completa, vigente y accesible. Pero una falta de registros exigidos puede ser hallazgo propio distinto al requisito original. Separar causa potencial, evidencia y conclusión.

## 5. Consecuencias operativas

La evaluación de configuraciones es una herramienta de prevención de deriva: después de aprobar baseline, comparar snapshot de cada build, revisar excepciones, validar efecto y continuar. Las excepciones llevan responsable, alcance, justificación y vencimiento. Verificar rollback en un entorno propio. No corregir directamente durante evaluación, salvo modificación de fixture explícita; preservar configuración anterior. En el módulo 21 se abordará hardening Linux; aquí la metodología no necesita acceso privilegiado.

**Laboratorio I:** [configuración](laboratorios/I-configuracion.md). Ejecuta caso de tipo erróneo, ausente y esperado. Redacta una entrevista hipotética y una prueba conductual complementaria. [Siguiente](12-triage.md).
