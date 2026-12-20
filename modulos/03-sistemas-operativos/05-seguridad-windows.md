# 3.5 — Modelo de seguridad de Windows

[Índice](README.md) · [Anterior](04-permisos-linux.md) · [Siguiente](06-identidad-directorio.md)

**Objetivo:** razonar sobre token, SID, descriptor de seguridad, derechos y UAC sin equiparar Windows a chmod.

## Identidades y objetos securizables

Windows identifica entidades mediante identificadores de seguridad (SID); un nombre de cuenta puede cambiar, un SID representa una entidad de seguridad. Al autenticarse, el sistema genera tokens que expresan identidad, grupos, privilegios y otros atributos. Procesos y, en ocasiones, hilos pueden usar contextos de seguridad pertinentes para las verificaciones. El token no es la contraseña ni un listado sencillo de permisos de archivo.

Un objeto securizable como un archivo NTFS tiene un descriptor de seguridad. Entre otros componentes puede contener SID del propietario, DACL (control discrecional) y SACL (auditoría y otras políticas según tipo de ACE). Una ACE expresa derechos y entidades a las que aplica; los derechos dependen del tipo de objeto.

| Concepto | Ejemplo conceptual | Pregunta que responde |
|---|---|---|
| SID | Identificador de grupo Lectores | ¿A quién corresponde? |
| Token | SID de Ana y grupos, atributos, privilegios | ¿Con qué autoridad se solicita acceso? |
| DACL | ACE de permitir lectura de informe | ¿Qué acceso discrecional se concede? |
| SACL | ACE de auditoría de intento | ¿Qué evento puede auditarse, con política adecuada? |
| Derechos | Leer datos, borrar, modificar DACL | ¿Qué operación se solicita? |

## Evaluación de ACE

Una solicitud de varios derechos requiere satisfacer todos. Para el subconjunto didáctico de ACE de permitir/denegar, el motor recorre la DACL ordenada y considera los SID aplicables y los derechos aún pendientes. Un permiso concedido anteriormente puede hacer que la evaluación termine antes de otra ACE. Por eso la frase «denegar siempre gana» es una simplificación engañosa: en DACL canónicas Windows ordena ACE para obtener la semántica prevista. Herencia, ACE de tipos especiales, grupos deshabilitados, restricciones e integridad obligatoria añaden detalles. No construyas ACL no canónicas ni uses el simulador para decidir sobre producción.

Distinción esencial: una DACL nula y una DACL vacía no son equivalentes. La nula no restringe discrecionalmente el acceso; una lista vacía no concede derechos a través de ACE. El resultado del acceso real también puede depender de privilegios y otros mecanismos. Nunca configures una DACL nula para aprender; solo la representaremos con None en el modelo Python.

## UAC y mínimo privilegio

UAC limita el uso cotidiano de autoridad administrativa y proporciona un proceso de elevación según política, tipo de cuenta y contexto. Una cuenta miembro de Administrators no implica que cada proceso tenga todos los privilegios administrativos disponibles. Una solicitud de elevación es una decisión: verificar origen, objetivo, permisos y efectos. No se debe cambiar la política UAC para «hacer funcionar» un comando de laboratorio.

Los derechos sobre un recurso compartido SMB y sobre el archivo en NTFS pueden combinarse y restringir el acceso; una ACL local no describe por sí sola la operación de red. Tampoco se deduce seguridad de que el explorador permita ver solo unas carpetas: la autorización efectiva de la operación solicitada es la prueba pertinente.

## Caso de estudio

Ana pertenece al grupo Lectores, con lectura de informes. Una ACE deniega escritura a Ana antes de una ACE que permitiría lectura/escritura al grupo. En nuestro modelo simple y ese orden, leer se concede, escribir se deniega y solicitar ambos derechos se deniega. Invierte el orden **solo dentro del modelo** para comprender la evaluación secuencial. En un Windows real no alteres ACL para reproducir ese caso.

Ejecuta [03-C](laboratorios/03C-dacl.md) y, si tienes Windows propio, [03-F](laboratorios/03F-powershell.md) para observar ACL del archivo temporal, sin cambiarlas. No publiques SIDs reales ni descriptor completo de un equipo empresarial.

**Fuentes:** R23–R25, R28.
