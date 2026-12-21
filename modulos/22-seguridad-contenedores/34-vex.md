# 34. VEX, excepciones de supply chain y gestión de deriva

[Índice](README.md) · [Anterior](33-scanner.md) · [Siguiente](35-firmas.md)

**Objetivo observable:** explicar el mecanismo y sus límites; contrasta igualdad de artifact, component, id y aprobación/vencimiento.

VEX comunica estados de afectación de un producto/componente frente a una vulnerabilidad, con formato y semántica dependientes del estándar. "not_affected" necesita justificación verificable, no es declaración libre de que el hallazgo molesta. Distingue not_affected, affected, fixed, under_investigation según especificación adoptada. El producto exacto puede ser digest y plataforma determinados; un nuevo build cambia contexto y exige re-evaluar excepción. Una CVE de libc estática puede persistir aunque paquete runtime no aparezca; una vulnerabilidad de dependencia del build puede influir artefacto sin estar en runtime.

El modelo de aula considera hallazgo LAB-22 severidad alta y exige mismo artifact, component e id, estado not_affected, evidencia, aprobación true y expires mayor que ahora. No intenta decidir explotabilidad, firma de VEX ni conformidad CycloneDX/OpenVEX; es una política de excepción explícita. Si expires=20 y ahora=20, se bloquea. No reutiliza excepción para otro digest. Un scanner que cambió DB respecto del anterior requiere trazar fecha para comparar.

| Condición | Decisión del fixture |
|---|---|
| alto sin VEX | BLOQUEAR |
| excepción válida y aprobada | EXCEPCION_REVISADA |
| expiración alcanzada | BLOQUEAR |
| digest diferente | BLOQUEAR |
| severidad baja/media | REVISAR, no aprobar automáticamente |

En producción, combina criticidad de activo, alcanzabilidad, contexto, fix/KEV cuando corresponda y compensatorios con dueño, plazo y retest. Mantén excepciones temporales centralmente y revisables. Que una dependencia sea opcional no prueba que no se carga. A veces la solución es reemplazar librería, no eliminar detección; nunca esconder findings mediante filtros globales sin registro. Una nueva imagen puede reparar vulnerabilidad e introducir otra. El indicador % findings cerrados debe conservar cobertura y excepciones vencidas.

## Consolidación práctica

Realiza el [laboratorio 25](laboratorios/25-vex.md) con [código original](codigo/vex.py). Otra imagen o tiempo igual a expiry bloquean; excepción sin evidencia bloquea. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R574, R579, R580, en [referencias](../../docs/referencias.md).
