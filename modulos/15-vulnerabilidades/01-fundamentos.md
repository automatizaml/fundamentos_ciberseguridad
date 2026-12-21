# 15.01 — La vulnerabilidad como propiedad verificable de un sistema

[Volver al módulo](README.md)

**Objetivos.** Distinguir debilidad, vulnerabilidad, precondición, amenaza, impacto, riesgo, hallazgo y remediación; expresar un hallazgo con identidad y alcance.

## Una propiedad que depende del contexto

Una vulnerabilidad no es un texto del catálogo CVE ni el número que le acompaña. Es una condición en software, hardware, configuración o proceso que permite violar una propiedad de seguridad bajo determinadas circunstancias. Un defecto funcional puede ser importante sin tener consecuencias de seguridad. Si una cuenta puede leer un documento ajeno a su tenant, se ha roto una propiedad de confidencialidad y autorización. La raíz puede ser una consulta sin condición de tenant, una política de aislamiento incorrecta, una decisión de autorización cacheada con una clave incompleta o datos de contexto de identidad que no se verifican. Diferentes raíces pueden producir un mismo síntoma. La misma raíz puede aparecer en productos distintos.

La seguridad no se evalúa comparando únicamente la interfaz de usuario con su especificación visual. Se necesitan invariantes: para cualquier usuario y documento en el dominio autorizado de prueba, si su tenant difiere, se deniega salvo regla expresa de acceso cruzado comprobada. Un invariante no debería depender del nombre del botón o de que la interfaz oculte un identificador. Debe mantenerse en cada ruta que pueda devolver o modificar ese documento.

| Concepto | Pregunta que resuelve | Ejemplo ficticio |
|---|---|---|
| Debilidad | ¿Qué diseño o implementación propicia fallos? | Autorización a nivel de objeto incompleta |
| Vulnerabilidad | ¿Qué propiedad concreta puede violarse? | Aislamiento del archivo en la versión B1 |
| Amenaza | ¿Qué situación o actor podría causar daño? | Acceso no autorizado a datos |
| Precondición | ¿Qué debe cumplirse? | Servicio, identidad y operación dentro del perfil evaluado |
| Impacto | ¿Qué efecto tendría la violación? | Divulgación de contratos ficticios |
| Riesgo | ¿Qué consecuencias y probabilidad son relevantes aquí? | Exposición de datos sensibles, continuidad y respuesta |
| Hallazgo | ¿Qué afirmación se sostiene con evidencia? | Política del fixture B1 no satisface invariante |
| Corrección | ¿Qué elimina o reduce la condición? | Centralización y comprobación de política |
| Retest | ¿Qué evidencia confirma el nuevo estado bajo igual alcance? | B2 satisface matriz de casos y regresión |

## Modelo causal

```mermaid
flowchart LR
 A[Debilidad] --> B[Condición en componente]
 B --> C[Precondiciones del contexto]
 C --> D[Propiedad de seguridad en riesgo]
 D --> E[Consecuencia de negocio]
 F[Inventario y evidencia] --> B
 F --> C
 G[Corrección y retest] --> B
```

La exposición del módulo 14 es una condición distinta de la aplicabilidad del aviso: un artefacto puede estar afectado aunque no esté accesible desde un origen concreto. Puede también estar expuesto sin contener una vulnerabilidad conocida. La falta de evidencia de un control no demuestra ni su ausencia ni su presencia. Por tanto, las columnas deben ser independientes: identidad, versión/build, aplicabilidad, alcance, autorización, impacto, señal global, evidencia, estado de corrección.

En un SaaS, el daño relevante no se limita a exponer una fila. Incluye pérdida de trazabilidad de firma, modificación de documentos, indisponibilidad de flujo de trabajo, incumplimiento contractual, restauraciones y errores de confianza. No asignar montos, probabilidades o categorías legales sin evaluación adicional.

## Qué significa confirmar

La detección inicial de una versión, dependencia estática o regla de configuración es un candidato. Se confirma o desestima mediante identificación de artefacto, aviso de proveedor, revisión de condición y evaluación de control autorizada. Una prueba negativa requiere oráculo, evidencia, alcance y reproducibilidad. No necesita demostrar daño real ni ejecutar código ofensivo. No se prueban activos desconocidos. En un servicio crítico, evidencia segura de versión y estado más revisión de proveedor puede ser mejor que una prueba disruptiva.

Proponemos el registro mínimo `(activo, build, componente, aviso, perfil, momento, fuente, evidencia)`. Si cambia un elemento, el significado cambia. Un escaneo antiguo no demuestra estado actual; un parche descargado no implica runtime parcheado. Un inventario puede desconocer el build del último despliegue; ese estado se mantiene indeterminado hasta revisar.

## Consolidación

Para tres servicios ficticios, dibuja una tabla con propiedad protegida e invariante medible. Explica por qué un CVE sin build asociado no es un hallazgo confirmado y por qué una puntuación de gravedad no equivale a probabilidad. Identifica el responsable del impacto, no solo el técnico del parche. En el [caso integrador](20-integracion.md) se aplica esta separación.

Referencias R226–R229 y R246 en [bibliografía](../../docs/referencias.md).
