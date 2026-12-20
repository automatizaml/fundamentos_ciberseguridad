# 3.4 — Archivos, directorios y permisos en Linux

[Índice](README.md) · [Anterior](03-identidades-linux.md) · [Siguiente](05-seguridad-windows.md)

**Objetivo:** interpretar modos octales, permisos de directorio, umask y ACL, y distinguirlos de acceso efectivo.

## Modos clásicos

Un archivo regular tiene grupos de bits de acceso para propietario (u), grupo (g) y resto (o). Cada bit r, w, x vale 4, 2, 1. El modo 0640 corresponde a u=rw-, g=r--, o=---. El cero inicial denota una notación octal convencional. En Python se escribe 0o640.

| Modo | u | g | o | Interpretación orientativa |
|---|---|---|---|---|
| 0600 | rw- | --- | --- | Archivo privado del propietario |
| 0640 | rw- | r-- | --- | Lectura por grupo permitido |
| 0750 | rwx | r-x | --- | Directorio compartido con grupo, sin acceso del resto |
| 0700 | rwx | --- | --- | Directorio privado |

Se elige **una** clase de permisos tradicionales: si coincide propietario, se consideran sus bits, aunque pertenezca al grupo y este tenga más derechos; de lo contrario se evalúa si corresponde al grupo, y si no, al resto. ACL y privilegios pueden ampliar o restringir la decisión; el modelo de laboratorio excluye esos elementos.

En un directorio: r permite listar nombres, x permite buscar/travesarlo (si los demás componentes permiten), w con x es relevante para crear o eliminar entradas. Poder modificar contenido de un archivo no es lo mismo que poder eliminar su nombre: la autorización de la operación de directorio es diferente. Sticky bit (como política de directorios compartidos), ownership, ACL y montajes añaden reglas. Evita extrapolar solo a partir de rwx de un fichero.

## Creación y umask

La máscara de creación quita bits a los modos solicitados cuando no interviene una ACL predeterminada relevante. No es una resta aritmética: se aplica bit a bit. Si un programa solicita 0666 y umask es 0027, el cálculo es 0666 & ~0027 = 0640. Para un directorio solicitado con 0777, produce 0750. No modifica archivos anteriores.

El directorio temporal de Python se crea de manera privada, junto al archivo sintético. En el laboratorio Bash se establece umask 077 solo dentro del script; no cambia la política global del host. Un archivo con modo 640 dentro de un directorio 700 no demuestra lectura efectiva por colegas: la ruta no permite atravesarlo.

## ACL, enlaces y resolución

POSIX ACL permite entradas por usuarios y grupos específicos y una máscara de clase de grupo. La máscara puede limitar los derechos efectivos reportados. Las ACL predeterminadas de directorios influyen en la creación de objetos. ls -l no describe todo el control; revisa getfacl cuando esté instalado. Cambiar el modo puede afectar la máscara y derechos efectivos.

Una ruta absoluta empieza en la raíz que ve el proceso. Una relativa se interpreta desde su directorio de trabajo salvo interfaces con descriptor de directorio. Un enlace simbólico apunta mediante un nombre; es posible que el destino cambie. Un enlace duro da otro nombre al mismo objeto bajo las restricciones del FS. No identifiques el objeto únicamente por nombre: verifica atributos y rutas según contexto. Una comprobación de existencia seguida de apertura es susceptible de carreras; para código productivo utiliza interfaces y patrones adecuados según el modelo de amenazas.

Los bits especiales setuid, setgid y sticky no corresponden a r/w/x ordinarios. Los privilegios especiales de ejecución son un asunto de revisión cuidadosa y no forman parte del laboratorio; no los actives por aprender permisos. El setgid de un directorio, por ejemplo, puede influir en el grupo heredado por objetos nuevos.

## Comprobar sin dañar

Ejecuta [03-B](laboratorios/03B-posix.md). Observa el modo con stat, calcula manualmente la clase y contrasta con el modelo. No uses chmod recursivo ni permisos globales amplios; incluso un cambio correcto de permisos puede impedir acceso a un servicio si no se considera toda la ruta.

Caso: el proceso portal obtiene PermissionError. Comprueba propietario, grupo, permisos del objeto y sus padres, identidad efectiva, ACL y políticas adicionales. No asumas que es una intrusión ni uses permisos universales. Si no puedes observar el recurso, documenta esa limitación.

**Fuentes:** R16, R18, R19, R20 y R22.
