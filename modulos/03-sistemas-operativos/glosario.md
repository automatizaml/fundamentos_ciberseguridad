# Glosario del módulo 03

[Índice](README.md)

| Concepto | Definición operativa |
|---|---|
| Kernel | Núcleo que media recursos y operaciones privilegiadas |
| Llamada al sistema | Interfaz de entrada controlada al kernel |
| Descriptor/handle | Referencia a recurso abierto en un contexto; semántica específica de cada SO |
| Proceso | Instancia de ejecución, recursos y contexto |
| Hilo | Flujo de ejecución dentro de un proceso |
| PID/PPID | Identificador de proceso y padre reportado |
| Planificador | Componente que distribuye capacidad de ejecución |
| Señal | Notificación a proceso/hilo en modelo POSIX según mecanismo |
| Timeout | Límite temporal de espera de una operación |
| UID/GID | Identificadores de usuario/grupo en sistemas Unix |
| Identidad efectiva | Credenciales utilizadas según operación |
| DAC/MAC | Modelos de autorización discrecional y obligatorio |
| Capability | Privilegio Linux dividido en facultades específicas |
| Modo de archivo | Bits de tipo, permisos y otros indicadores; modo de permisos es subconjunto |
| Umask | Máscara de creación de permisos |
| ACL | Lista de reglas de acceso |
| SID | Identificador de seguridad Windows |
| Token | Contexto de seguridad del sujeto Windows |
| DACL | ACL de acceso discrecional Windows |
| SACL | ACL de sistema, entre otras funciones de auditoría |
| ACE | Entrada de ACL |
| UAC | Mecanismos de control de elevación de cuentas |
| AD DS | Servicios de directorio de dominio de Windows |
| OU | Unidad organizativa para agrupación, delegación y aplicación de políticas |
| GPO | Objeto de directiva de grupo |
| Kerberos | Protocolo de autenticación con tickets |
| systemd | Gestor de sistema y servicios en muchas distribuciones Linux |
| SCM | Service Control Manager Windows |
| Journal/Event Log | Sistemas de registros de eventos de plataforma |
| Línea base | Estado esperado documentado y verificable |
| UTC | Referencia temporal común que facilita correlación |
| JSONL | Registros JSON separados por saltos de línea |
| Hash | Huella de bytes según algoritmo; no acredita autor por sí solo |

La identidad del SO y la autorización de negocio son diferentes. Permiso, política y prueba efectiva no son sinónimos.
