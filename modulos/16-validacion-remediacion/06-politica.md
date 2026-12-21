# 16.06 — Autorización multitenant: del rol a la decisión concreta

[Índice](README.md) · [Laboratorio E](laboratorios/E-permisos.md)

**Objetivo:** especificar y comprobar una decisión que depende de sujeto, objeto, acción y estado.

Autenticación establece quién es el principal mediante una prueba apropiada. Autorización determina qué puede hacer. En el laboratorio las identidades son instancias fijas elegidas internamente, no datos autenticados por una petición real. Es importante no interpretar la posibilidad de llamar a una función con un nombre de fixture como un mecanismo de identidad de producción.

Un RBAC puro puede asociar permisos a roles; en multitenancy la decisión también necesita ámbito y atributos del recurso. Representamos el sujeto s=(id, tenant, rol, activo), recurso r=(id, tenant, propietario, estado) y acción a. El predicado comienza verificando s activo, tenant no vacío e igual al del recurso, rol y estado conocidos. Después evalúa una lista cerrada de acciones. Sin coincidencia, deniega. No existe una cláusula que conceda acceso por defecto.

| Operación | Condición adicional: mismo tenant y sujeto activo |
|---|---|
| leer | aprobado, propietario, o revisor de documento en revisión |
| enviar | autor propietario en borrador |
| aprobar | revisor distinto del propietario y en revisión |
| archivar | revisor distinto del propietario y aprobado |

La lectura de un archivado por su propietario es intencional; no lo lee un lector ordinario. La separación de funciones impide que el propietario apruebe su propio documento, incluso si su rol cambia a revisor. Si el negocio requiere una excepción, debe especificarse como requisito nuevo, no abrir un acceso implícito.

## Punto de decisión y punto de aplicación

El PDP conceptual evalúa la política; el PEP controla la operación sobre el recurso. La función permitido no protege nada si la operación omite invocarla. En Portal.operar se obtiene el documento usando el tenant confiable, se aplica la política, luego se ejecuta la acción dentro de una transacción. La separación facilita probar el predicado aislado y la integración real por caminos distintos. La ausencia del recurso y la denegación devuelven la misma estructura 404 en este modelo; eso reduce una distinción observable de contenido, sin afirmar equivalencia de tiempos, cachés o logs accesibles.

## Matriz de verdad y estado

En un documento de A propiedad de ANA en revisión, BETO revisor puede aprobar; ANA autor no; CLARA lectora no; DANI de B no; ELI revisor inactivo no. La matriz de tests declara manualmente acciones permitidas para cinco sujetos y cuatro estados y compara cuatro decisiones por fila. No construye la verdad esperada invocando el control. Verifica también cambios de rol y estado desconocido.

La misma idea sirve para aislamiento de nómina: acceder a una liquidación exige no solo rol RRHH sino sociedad, unidad autorizada, objeto, estado y finalidad. No se usan empleados ni liquidaciones reales en el ejercicio.

**Actividad:** propone una nueva operación de lectura de históricos para un rol ficticio. Primero escribe su tabla de verdad, define casos de conflicto y evalúa si la política debe cambiar. No añadas un permiso por omisión.

Referencias: R256, R257, R266.
