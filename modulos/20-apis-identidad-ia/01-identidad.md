# 20.01 — Identidad digital, sujeto, actor y autoridad

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L01-identidad.md) · [Código](codigo/identidad.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### El modelo que organiza todo el módulo

Una API recibe una operación, no una prueba de que es legítima. El usuario afirma ser Ana, el navegador presenta una credencial, el emisor ha realizado un proceso de autenticación, y la API decide si Ana puede modificar el documento 123. Son cuatro hechos diferentes. Un token firmado puede representar identidad auténtica y aun así no autorizar el recurso solicitado. Una sesión válida puede subsistir después de una baja mal gestionada. La identificación de una máquina tampoco demuestra que actúe por cuenta del usuario correcto.

La unidad básica es el principal: sujeto que recibe autoridad. Puede ser persona, servicio, dispositivo o proceso. El actor puede actuar en nombre de un sujeto; un worker de recuperación actúa como servicio, pero su actividad no debería adquirir automáticamente toda la autoridad de Ana ni la de un administrador. Registra sujeto, actor, aplicación, tenant, recurso y finalidad por separado. El identificador de negocio debe ser estable; el correo es mutable y puede reasignarse.

| Etapa | Pregunta | Evidencia |
|---|---|---|
| Identificación | ¿Quién afirma ser? | Identificador |
| Autenticación | ¿Qué prueba presentó? | Resultado de autenticador |
| Federación | ¿Qué emisor resulta confiable? | Declaración con audiencia |
| Autorización | ¿Qué acción sobre qué recurso? | Decisión contextual |
| Ejecución | ¿Qué cambió? | Estado antes y después |
| Auditoría | ¿Qué evidencia conservamos? | Evento acotado |

El proveedor verifica autenticadores; el cliente obtiene credenciales; la API valida el perfil de credencial y aplica permisos; el repositorio limita filas; la auditoría registra decisiones y resultados. Un sistema puede cumplir varias funciones, pero no colapsar los contratos. Para una firma importa quién se autenticó, cuándo, con qué método, para qué cliente y qué documento aceptó. La firma electrónica del módulo 12 constituye otra capa; no surge automáticamente por poseer un JWT.

### Invariante de aula y diseño

La decisión sobre (sujeto, actor, tenant, acción, recurso, contexto) es permitir sólo si identidad vigente, perfil de credencial, autoridad de acción y relación con el recurso son verdaderas. Editor A no puede editar B. Aunque el cliente mande tenant B, la selección deriva de membresía comprobada. Un actor de servicio con permiso de búsqueda no adquiere capacidad de firma.

En identidad.py hay principales inmutables, versión y baja. La propiedad tenant no se toma del cuerpo. La versión ayuda a invalidar permisos antiguos, pero no demuestra propagación a todas las réplicas. Diseña un inventario de usuarios, administradores, jobs, conectores y cuentas de emergencia: dueño, alcance, revocador y consecuencias de baja. No reutilices identidad humana para worker.

**Pregunta:** Ana pertenece a A y B. ¿Puede elegir B? Sólo como solicitud de contexto, después de validar membresía y construir autoridad acotada a B, no como parámetro que sustituye la identidad.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L01-identidad.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R377, R378, R379 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
