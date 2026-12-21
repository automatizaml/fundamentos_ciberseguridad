# 18.27 — Protección de datos persistidos: cifrado, secretos, privilegios de administración y retención

[Índice](README.md) · [Plantillas](README.md#plantillas) y [laboratorio integrador](laboratorios/X-integrador.md).

**Objetivo:** Identificar los límites de la arquitectura y diseñar controles y casos de aceptación específicos, distinguiendo evidencia y propuesta.

La protección de una base debe cubrir el ciclo completo de la información. Antes de persistir un campo, preguntar si es necesario, durante cuánto tiempo y quién lo consulta. La clasificación de Firmatraza puede distinguir identificación de firmante, evidencia de consentimiento, documento firmado y registros técnicos. Deepquery puede tener texto, vector, historial de preguntas y respuesta. Los datos de compensaciones y nómina suelen tener alta sensibilidad. No asumir que un identificador seudónimo deja de ser personal si puede vincularse con otros sistemas.

| Capa | Control esperado | Lo que no resuelve |
|---|---|---|
| Transporte | Canal privado y autenticación de servidor con TLS donde corresponda | Permisos lógicos, datos al llegar al cliente |
| Disco y backup | Cifrado de volumen/objeto, acceso y llaves separados | Lectura por cuenta autorizada o servidor activo comprometido |
| Campo/aplicación | Cifrado autenticado de campos seleccionados, llaves con versiones y contexto | Búsqueda exacta/general sin diseño, compromiso de aplicación con acceso a llave |
| DB | ACL, RLS, constraints y auditoría | Administrador privilegiado, copias ya exportadas |
| Cliente/BI | Minimización, ACL de archivos, revocación, retención | Copias fuera de control que ya se compartieron |

Para cifrado de campo es importante el dato asociado de cifrado autenticado, que puede vincular identidad lógica de tenant/registro/versión cuando el diseño lo requiere; la aplicación debe recuperar la clave correcta y verificar etiqueta antes de utilizar texto. No inventar esquema criptográfico; usar bibliotecas evaluadas, arquitectura de DEK/KEK y rotación del módulo 10. Un KMS externo puede permitir separación de funciones y registro de operaciones, pero introduce dependencias y coherencia/recuperación, y aplicaciones con permiso de desencriptar siguen siendo sujetos de confianza. Para búsqueda sobre datos cifrados, no emplear cifrado determinista sin analizar filtración de igualdad/frecuencias. Hash simple de RUT/correo es fácil de relacionar por baja entropía; no es anonimización. La contraseña de usuario requiere un KDF adecuado (módulo 10), distinta de la credencial del motor.

Consentimiento, retención y eliminación tienen consecuencias técnicas: borrado lógico no destruye datos físicos inmediatamente, versiones MVCC, réplicas, logs, WAL, dumps, índices y copias externas tienen su propio ciclo. Diseñar el tratamiento conforme a obligaciones aplicables y políticas, sin declarar conformidad legal desde este curso. Debe existir trazabilidad de baja, proceso de restauración que no reintroduzca datos retirados indebidamente y control de accesos históricos. Para backups inmutables, conciliar retención y obligaciones de supresión con asesoría especializada. No eliminar archivos del motor manualmente.

Administrador, backup, monitor y proveedor cloud pueden tener visibilidad amplia. Separar las responsabilidades, revisar accesos privilegiados, procesos break-glass temporales con registro, identificación de claves, pruebas de restauración y baja de credenciales. Un tenant dedicado puede reducir radio de impacto, pero no elimina operadores de infraestructura. Evalúa amenazas y controles con la matriz del módulo 17.

Esta ampliación es conceptual; no implementa cifrado nuevo ni configura servicios. Practica completando plantilla de clasificación y recuperación para un sistema ficticio.

## Referencias

R314, R315, R322, R323; consultar [fuentes primarias y versiones](../../docs/referencias.md).
