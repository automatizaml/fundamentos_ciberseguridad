# 15.15 — KEV, SSVC, señales y tiempo de evidencia

[Volver al módulo](README.md) · [Laboratorio L](laboratorios/L-senales.md)

**Objetivos.** Combinar fuentes sin confundir su semántica, mantener fecha y cobertura de snapshots, introducir decisiones categóricas.

El catálogo KEV de CISA identifica vulnerabilidades con evidencia conocida de explotación y proporciona información para remediación. No es un inventario de sistemas comprometidos de nuestra organización ni catálogo exhaustivo de todas las explotaciones. Estar listado no indica afectación de nuestro build. No estar listado significa únicamente ausencia de ese registro en el catálogo completo consultado a la fecha; no demuestra falta de actividad. Una exportación incompleta o vencida ni siquiera permite afirmar ausencia en el catálogo. CISA asocia acciones y fechas al catálogo; las obligaciones federales estadounidenses específicas no son automáticamente plazos legales de empresas chilenas. Se deben evaluar contratos y normativa aplicable por separado.

| Señal | Pregunta | Dominio |
|---|---|---|
| CVSS | ¿Qué severidad técnica tiene la condición? | Métricas de gravedad |
| EPSS | ¿Qué probabilidad de actividad global se estima para ventana futura? | Predicción 30 días |
| KEV | ¿Hay evidencia conocida de explotación recogida por CISA? | Catálogo y corte |
| SSVC | ¿Qué categoría de decisión corresponde considerando contexto? | Árbol orientado a interesados |
| VEX | ¿Cuál es estado de afectación comunicado sobre producto? | Revisión concreta |
| Inventario | ¿Qué hay efectivamente desplegado? | Activo y build |
| Control | ¿Qué propiedad ha verificado el propietario? | Perfil y evidencia |

SSVC es Stakeholder-Specific Vulnerability Categorization: familia de métodos de apoyo a decisiones que utilizan árboles con puntos de decisión, en lugar de sumar números. Existen variantes y actores con objetivos distintos: coordinador, proveedor, despliegue. La guía de CISA orienta a tomar decisiones a partir de explotación, automatización, impacto técnico, prevalencia en misión y bienestar público, con categorías de acción. Consultar la variante concreta y su versión. El modelo P1/P2/P3 de este módulo **no implementa SSVC**, aunque comparte la idea de una política transparente y reproducible. No usar el nombre SSVC para una matriz interna que no aplica sus reglas.

## Unión temporal de fuentes

Un registro EPSS debe conservar probabilidad p, percentil, fecha de publicación/snapshot y versión de modelo. Un conjunto KEV debe conservar referencia, fecha y completitud; se añade una columna de vigencia acordada. No mezclar score de ayer y KEV parcial de hace semanas para presentar una fotografía actual sin indicarlo. Implementamos ventana didáctica inclusiva de 2 días, no un plazo oficial. Si una fuente faltante o vencida contiene un estado anterior, mantener histórico pero no afirma actualidad. Para p=0.08 y percentil=.94, ambos son campos independientes y conservados como Decimal. Si el ID está en catálogo, estado True; si no y la exportación completa/fresca, False; si no hay cobertura suficiente, None.

El [programa senales.py](codigo/senales.py) opera con IDs LAB, sin consultas externas. También rechaza fechas futuras, NaN y valores fuera de [0,1]. Presencia en snapshot parcial puede documentarse positivamente si evidencia vigente; ausencia no. Fuentes auténticas requieren validación de procedencia, contrato de descarga y versión; el modelo no firma ni obtiene feeds.

## Decisión práctica

Una señal positiva KEV para un artefacto local afectado puede activar respuesta urgente incluso con EPSS moderado o CVSS medio. Una señal potencialmente relevante para artefacto desconocido exige validar aplicabilidad con prioridad y no descartar porque número CVSS no exista. Cuando hay sospecha de incidente, coordinar con respuesta a incidentes, no convertir todo en tarea rutinaria de parche. La clasificación interna puede mantener alertas altas de validación sin afirmar explotabilidad local.

Ejercicio L: avanza el corte más de dos días y observa que KEV y EPSS quedan None. Cambia ID de referencia sobre catálogo parcial y luego completo. ¿Qué diferencia hay entre False y None? Referencias R247–R250.
