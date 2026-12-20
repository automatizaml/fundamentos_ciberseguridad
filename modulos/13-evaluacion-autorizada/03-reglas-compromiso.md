# 03. Reglas de compromiso (RoE), exclusiones y gestión de cambios

## Objetivos

Preparar reglas de compromiso ejecutables, especificar parada y recuperación, gestionar cambios sin ampliar de manera implícita la autorización. Prerrequisito: lección 02.

## 1. De la carta al contrato operativo

El documento de autorización responde quién y qué; las RoE (Rules of Engagement) traducen la autorización a decisiones operativas. Deben ser suficientemente precisas para que dos evaluadores lleguen a la misma conclusión ante una petición. No son una lista de herramientas. Se acuerdan por versión: una nueva técnica requiere revisión si no está contemplada, incluso cuando el objetivo no cambie. Se separan la aprobación de la ejecución y el criterio de aceptación.

Campos mínimos:

- Identificador de evaluación, responsables y canal de escalamiento.
- Límites de sistema: ambiente, versiones, assets, cuentas ficticias, acciones y métodos.
- Ventana horaria con zona explícita, inicio inclusivo, término exclusivo.
- Exclusiones e interdependencias: servicios de terceros, datos reales, producción, disponibilidad, identidades privilegiadas no acordadas.
- Presupuesto de acciones, concurrencia, duración, latencia/errores tolerables, pausa.
- Procedimiento de preparación, monitoreo, recuperación y limpieza.
- Clasificación evidencias, acceso por rol, retención, entrega, eliminación.
- Política de comunicación de hallazgos y respuesta a incidentes.
- Criterios de conclusión y retest, cambios y revocación.

Para este curso, los únicos objetos son fixtures locales offline y, en un laboratorio, un servidor propio efímero 127.0.0.1, sin destino parametrizable. El supuesto de autorización no se amplía al equipo real, a otros servicios de loopback ni a la red doméstica.

## 2. Matriz de permisos original

| Activo | Actor | Examinar | Entrevistar | Prueba acotada | Modificar |
|---|---|---:|---:|---:|---:|---:|
| portal-lab fixture | evaluador-a | Sí | No | Sí | No |
| bd-lab sintética | evaluador-a | Sí | No | Sí, snapshot | Solo regeneración fixture |
| proveedor-ficticio | evaluador-a | No | No | No | No |
| prod-ficticia | cualquiera | No | No | No | No |

Se escribe la matriz con IDs inmutables, no descripciones que pueden referirse a varios ambientes. Una herramienta que recibe un URL no puede inferir que está autorizado. Cuando haya coincidencias ambiguas se bloquea. El límite de acciones cuenta cada intento, incluidos los fallidos; no reiniciar una cuota por conveniencia. Ventanas por técnica no se deben fusionar automáticamente.

## 3. Gestión de revisión

```mermaid
stateDiagram-v2
 [*] --> Borrador
 Borrador --> Aprobado: responsables aprueban versión
 Aprobado --> EnEjecucion: preflight
 EnEjecucion --> Suspendido: alerta o revocación
 EnEjecucion --> Finalizado: limpieza y evidencias
 Suspendido --> Finalizado: cierre seguro
 Aprobado --> Borrador: nueva propuesta revisada
```

La tabla de versiones no sobrescribe la anterior. La propuesta referencia revisión base, delta de assets/métodos, justificación, nuevos riesgos, prueba y reversión. Los responsables autorizan el cambio antes de cualquier ejecución; se registra la hora y se notifica a operaciones. Si dos revisiones parten de la misma base, la segunda no debe reemplazar a la primera sin reconciliación. Es un problema de concurrencia: aplica control optimista (compare-and-set de revisión). Si se amplían acciones a un activo excluido, una sesión de laboratorio las mantiene denegadas.

El script [cambios.py](codigo/cambios.py) proporciona una propuesta inmutable y operación activar con versión esperada. La confirmación requiere dos booleanos de aula; no son firma digital. Una revisión nueva puede alterar permisos simbólicos, pero las exclusiones no se relajan en la misma sesión. La aprobación no se modela mediante datos externos; no es controlador de ejecución real. [Laboratorio B](laboratorios/B-cambios.md).

## 4. Presupuesto inicial de aula y parada

Ejemplo explícito: tres solicitudes HTTP propias por ejecución, secuenciales, timeout acotado, sin carga ni redirecciones, sin escaneo, sin modificación de servidor real. Un límite pequeño reduce consecuencias, no vuelve seguro un destino prohibido. El preflight verifica que el fixture que se prueba coincide con el plan. Un resultado extraño no otorga permiso de ampliar pruebas.

El TTL de decisión no cancela una operación ya iniciada por arte de magia. La herramienta debe cortar nuevos trabajos, tener timeouts de I/O y recuperación documentada. Monitorizar salud del sistema es una responsabilidad independiente. Si se observa latencia, error inesperado, identidad incorrecta o cambio de alcance, se detiene el trabajo de forma enclavada: un siguiente estado saludable no desbloquea automáticamente la sesión. Reinicio requiere evaluación del responsable y revisión.

## 5. Conflictos y normalización

- Permiso textual «toda la red» y exclusión explícita de producción: exclusión prevalece y se pide precisión antes de ejecutar.
- Técnico quiere verificar una API real porque el fixture no reproduce el comportamiento: registrar limitación, no cambiar destino.
- Ventana 10:00 a 12:00 hora local, equipo evaluador en otra región: guardar instante con offset y zona IANA; comprobar DST y utilizar UTC para comparar.
- Resultado reportado pero se libera una nueva versión: el retest requiere identificar y autorizar esa versión.
- Persona pide ampliar alcance por un canal informal: registrar propuesta, no activar.

**Actividad.** Completa la [plantilla RoE](plantillas/01-roe.md) con PortalLab, elige límites, exclusiones, procedimiento de interrupción y recuperación. No completes con activos reales. Genera una propuesta de cambio, la rechazas por falta de aprobación y explicas qué evidencia documentar.

**Referencias:** R192, R196–R198. [Siguiente](04-metodologias.md).
