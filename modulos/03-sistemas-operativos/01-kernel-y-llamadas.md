# 3.1 — El sistema operativo como mediador

[Índice](README.md) · [Siguiente](02-procesos-hilos.md)

**Objetivo:** reconstruir el recorrido de una lectura de archivo y distinguir hardware, kernel, biblioteca, shell y aplicación.

## Problema

Una aplicación de SAD guarda un informe de nómina ficticio. ¿Por qué el proceso web no debería poder leer todos los archivos del servidor, aunque se ejecuten en el mismo computador? El procesador distingue niveles de privilegio y la MMU protege páginas (módulo 02), pero el kernel construye abstracciones y políticas sobre esos mecanismos. El usuario no manipula directamente controladoras o memoria física para abrir un archivo.

## Capas y llamadas al sistema

| Capa | Ejemplo | Responsabilidad |
|---|---|---|
| Hardware | CPU, RAM, disco | Ejecutar, almacenar y transferir |
| Kernel | Linux, núcleo NT | Procesos/hilos, memoria, E/S, objetos y verificaciones |
| Interfaz de sistema | open/read en POSIX; interfaz Win32 | Solicitar operaciones |
| Bibliotecas y runtimes | libc, Python, .NET | Abstracciones y traducción de solicitudes |
| Aplicación/shell | Portal, Bash, PowerShell | Lógica propia e interacción |

Una llamada al sistema es una entrada controlada al kernel, no cualquier llamada a función. Muchas llamadas de biblioteca no necesitan entrar al kernel; una operación de alto nivel puede realizar varias solicitudes o servirse de datos ya almacenados en búfer. En Windows, muchas aplicaciones usan Win32 u otras APIs documentadas y no dependen directamente de números de llamadas internas.

```mermaid
flowchart TD
    A[Aplicación: leer informe] --> B[Runtime / biblioteca]
    B --> C[Interfaz de llamada al sistema]
    C --> D[Kernel: resuelve ruta y comprueba acceso]
    D --> E{Permiso y recurso disponibles}
    E -->|Sí| F[Objeto de archivo y lectura]
    E -->|No| G[Error al llamador]
    F --> H[Datos o EOF]
```

El control depende de la operación y su contexto. Abrir un nombre implica resolver componentes de la ruta, buscar permisos, crear una referencia al objeto y devolverla. Leer a partir de una referencia abierta no significa que el nombre original siga apuntando al mismo objeto. Una lectura puede satisfacerse desde caché, sin recorrer inmediatamente el dispositivo.

En POSIX el descriptor de archivo es un entero de la tabla del proceso; en Windows un handle es un identificador opaco de un objeto del kernel (con derechos concedidos). Ambos permiten referenciar recursos, aunque sus semánticas no son idénticas. Cierra los recursos cuando termines: las fugas de descriptores y handles pueden agotar límites y afectar disponibilidad.

## Kernel y espacio de usuario

Linux es un kernel, no una distribución. Ubuntu combina kernel, utilidades, bibliotecas, gestor de paquetes y servicios; algunas distribuciones emplean systemd y otras no. Windows NT integra un modelo de objetos, seguridad, drivers y subsistemas; PowerShell es una interfaz diferente del kernel. Cambiar de shell no otorga privilegios.

Un fallo de un proceso de usuario debería quedar contenido dentro de su contexto; un defecto en un driver o kernel puede afectar a todo el sistema. Las interfaces del kernel son una superficie de seguridad importante. El principio de mínimo privilegio se aplica tanto a aplicaciones como a extensiones y componentes que operan con autoridad elevada.

## Ejemplo: una solicitud y dos controles

La aplicación web ejecuta una lectura: primero el control de acceso de la aplicación debe comprobar que el solicitante puede ver ese registro. Segundo, el proceso del portal accede al archivo o a una conexión de base de datos usando su propia identidad de servicio. Si la aplicación permite a un usuario B leer la información de A, el SO puede considerar legítimo el acceso del proceso web; no conoce necesariamente al usuario de negocio.

Lo inverso también ocurre: la autorización web es correcta, pero el proceso carece de permiso sobre su archivo. El resultado es un error operacional, no prueba de intrusión.

## Práctica de consolidación

Crea el archivo temporal propio en [03-B](laboratorios/03B-posix.md) y dibuja los límites de confianza. Identifica la diferencia entre el retorno de una operación y el resultado de negocio. Explica por qué un servidor puede devolver HTTP 200 y, aun así, almacenar un informe incompleto.

## Errores frecuentes

- Confundir kernel con distribución o shell.
- Confundir usuario de aplicación con identidad del SO.
- Suponer que la lectura física de disco ocurre siempre.
- Tratar un permiso de archivo como sustituto de autorización de aplicación.
- Creer que el kernel verifica la integridad lógica de un JSON por sí solo.

**Fuentes:** R08, R15, R16 y R22 en [referencias](../../docs/referencias.md).
