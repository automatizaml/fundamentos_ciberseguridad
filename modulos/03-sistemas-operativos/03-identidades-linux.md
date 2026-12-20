# 3.3 — Identidad y privilegios en Linux

[Índice](README.md) · [Anterior](02-procesos-hilos.md) · [Siguiente](04-permisos-linux.md)

**Objetivo:** separar identidad, autenticación, autorización y privilegios; interpretar UID, GID, grupos y capabilities.

## Identidad frente a autenticación

Un usuario puede tener nombre visible y UID numérico. En Linux, los procesos tienen credenciales que incluyen identificadores de usuario y grupo, y grupos suplementarios; hay variantes real/efectiva/guardada y relacionadas con verificaciones de archivos. Una cuenta de servicio puede no permitir inicio de sesión interactivo, pero tener un proceso ejecutándose bajo su UID.

La autenticación verifica una identidad declarada; autorización decide operaciones permitidas; auditoría registra hechos según configuración. Al decir que una contraseña es válida no se ha decidido si la persona puede acceder a nóminas o administrar un servidor.

Los servicios de resolución de nombres pueden usar archivos locales y otros mecanismos configurados. La utilidad id consulta la identidad de ejecución, y getent utiliza fuentes configuradas; sus resultados pueden contener información privada o depender de servicios de identidad. No debes publicar listados de una organización real. En laboratorio usa cuentas sintéticas y la identidad propia.

## Credenciales y transiciones

Un proceso hijo suele heredar credenciales salvo mecanismos de cambio de identidad. Si el administrador inicia una aplicación con autoridad mayor que la necesaria, los errores de la aplicación pueden afectar recursos adicionales. Elevar privilegios para solucionar un error de permisos es una mala primera respuesta: verifica primero qué identidad y operación requieren acceso.

Sudo consulta una política de autorización para ejecutar operaciones bajo otra identidad. Es preferible un permiso acotado y auditable a dar acceso indiscriminado. El objetivo no es memorizar sudo sino justificar por qué una tarea requiere elevación, quién la aprueba y cómo revertirla.

## Capabilities y MAC

Linux divide parte de los privilegios tradicionalmente asociados a root en capabilities. Las capabilities relevantes dependen del proceso, de sus conjuntos y de namespaces. Tener UID 0 dentro de un contenedor no equivale necesariamente al UID 0 del anfitrión; conservar capacidades innecesarias sigue implicando riesgo. Las capabilities no son lo mismo que permisos r/w/x de archivos.

El control discrecional (DAC) deja decisiones en parte en manos del propietario del objeto y las políticas de permisos. El control obligatorio (MAC), por ejemplo mediante SELinux o AppArmor según configuración, añade restricciones más allá de los bits clásicos. También importan montajes, namespaces y filtros de llamadas al sistema. Un modo de archivo permisivo no puede probar que todo acceso sea posible.

```mermaid
flowchart TD
    A[Operación solicitada] --> B[Credenciales del proceso]
    B --> C[Derechos sobre recurso]
    C --> D[Políticas adicionales]
    D --> E{Resultado}
    E --> F[Concedido o error]
```

El dibujo es conceptual; el orden real y los controles dependen de la operación y del kernel.

## Aplicación al portal SAD

Separa la cuenta de despliegue de la cuenta que ejecuta el portal y de la que efectúa copias. La cuenta del portal no debería administrar el servicio de respaldo. El gestor de base de datos tiene sus propios roles, diferentes del UID Linux. Una credencial de DB con permiso de lectura global puede superar el aislamiento lógico de tenants aunque el proceso tenga UID sin privilegios administrativos.

Ejemplo de matriz propuesta:

| Identidad ficticia | Código aplicativo | Datos activos | Copias |
|---|---|---|---|
| despliegue | publicar versión aprobada | sin lectura habitual | sin acceso |
| portal | lectura de código | operaciones mínimas | sin acceso |
| respaldo | sin modificación | lectura autorizada para respaldo | escribir/retención definida |

No es una configuración directa del kernel: convierte cada celda en pruebas de acceso permitido y denegado en un entorno propio antes de adoptar políticas. La segregación no elimina la necesidad de autorización por registro de negocio.

**Fuentes:** R15–R18 y R08.
