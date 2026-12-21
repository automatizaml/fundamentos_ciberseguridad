# 15.05 — CWE: de síntoma a causa raíz

[Volver al módulo](README.md)

**Objetivos.** Clasificar un defecto al nivel justificado por evidencia y escoger una corrección estructural.

CWE es un catálogo de tipos de debilidades de software y hardware. No es una lista de versiones vulnerables ni una puntuación. Una entrada puede tener diferentes niveles de abstracción: categorías para organizar conocimiento, clases conceptualmente amplias, bases más concretas y variantes ligadas a circunstancias o tecnologías. El nivel más específico sustentado por evidencia suele orientar mejor prevención; especificidad falsa empeora reportabilidad. Revisar notas de mapeo de la entrada y no usar una categoría amplia como si fuese causa comprobada cuando no se dispone de detalle.

| Familia | Ejemplo conceptual | Control estructural |
|---|---|---|
| CWE-125 | Lectura fuera de límite de objeto | Validaciones de frontera, tipos y herramientas de prueba |
| CWE-787 | Escritura fuera de extensión | Contratos de tamaño y memoria segura |
| CWE-190 | Desbordamiento aritmético | Control de rangos y representación |
| CWE-416 | Lifetime inválido | Propiedad de objetos y liberación segura |
| CWE-362 | Sincronización insuficiente | Invariantes transaccionales y coordinación |
| CWE-862 | Ausencia de comprobación de autorización | Función central de política, pruebas negativas |
| CWE-863 | Autorización aplicada incorrectamente | Verificación de condiciones y contexto |
| CWE-89 | Mezcla de datos y sintaxis SQL | Parámetros y separación de construcción |
| CWE-79 | Neutralización incorrecta en generación web | Codificación contextual y APIs seguras |
| CWE-209 | Mensaje de error con información sensible | Exposición mínima de error y registro controlado |
| CWE-400 | Consumo no controlado de recursos | Límites, cuotas, backpressure y timeouts |

No todo caso de error aparente se mapea de inmediato. Supongamos que una aplicación ficticia devuelve datos de otro tenant. Si no hay comprobación de permisos puede tratarse de CWE-862; si existe y usa el tenant equivocado, puede corresponder una clase de autorización incorrecta. Si se observa solo el síntoma y no está disponible el código ni descripción suficiente, registrar una sospecha, no concluir la causa. En una publicación de aviso de proveedor, validar si el CWE publicado es más específico de lo que la evidencia del caso permite.

## Método

1. Describir invariante: el registro de T2 no debe ser devuelto por lectura de T1 salvo excepción.
2. Identificar frontera donde se toma decisión: política en la aplicación, persistencia, caché, integración.
3. Obtener evidencia ya autorizada: código propio, diseño, prueba de control, revisión del responsable.
4. Clasificar la raíz y consecuencias por separado.
5. Aplicar cambio que elimina raíz y crear regresión que verifica la propiedad.
6. Analizar otras rutas propias que reutilizan la misma función de política, solo en revisión de alcance autorizada.

Una vulnerabilidad puede tener varias debilidades en cadena; indicar relación causal y grado de certeza. En métricas de programa, agrupar por CWE ayuda a orientar formación, revisión y diseño. No sumar apariciones repetidas de un mismo hallazgo como fallos independientes si tienen misma identidad de componente, aviso y build. Tampoco fusionar afectaciones de despliegues diferentes sin evaluación.

## Ejemplo de gestión

Una plataforma de firma puede tener dos hallazgos independientes: falta de validación de longitud en un parser y autorización incorrecta para consulta documental. Su impacto de negocio es diferente: disponibilidad/integridad del parser según evidencia y confidencialidad de registros según autorización. Ambas tienen acciones distintas. El informe debe permitir al desarrollador entender la raíz, al responsable de negocio estimar consecuencia y al revisor verificar corrección.

Práctica: compara las funciones de [limites.py](codigo/limites.py) y [autorizacion.py](codigo/autorizacion.py); identifica qué invariantes previenen familias de CWE y qué no evalúan. Ninguna función es prueba de ausencia de otras debilidades. Referencia R229 (guía MITRE de mapeo).
