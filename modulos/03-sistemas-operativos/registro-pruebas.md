# Registro técnico — módulo 03

[Índice](README.md)

Fecha 19-12-2026. Entorno: Linux x86_64, Debian 13, CPython 3.12.16, Bash 5.2.37, GNU coreutils 9.7. Sin dependencias Python externas, sin red ni privilegios añadidos. Se usaron archivos temporales y datos inventados.

| Verificación real | Resultado observado |
|---|---|
| python3 -m unittest discover -s tests -v | 27 pruebas aprobadas (5 procesos, 7 POSIX, 9 DACL, 6 eventos) |
| python3 codigo/procesos.py | Hijos propios con retorno 0 y 7, PPID correcto, timeout controlado |
| python3 codigo/permisos_posix.py | Matriz esperada y modos del archivo de ensayo 640 → 600; directorio 700 |
| python3 codigo/dacl_modelo.py | Lectura concedida; escritura y solicitud conjunta denegadas; DACL vacía no concede |
| python3 codigo/eventos.py | 3 eventos backup-demo, 2 portal-demo; 1 error backup-demo; línea 6 inválida |
| bash -n codigo/diagnostico.sh | Sintaxis Bash comprobada |
| bash codigo/diagnostico.sh | Archivo 600, directorio 700, 19 bytes, SHA-256 c497df0609817ecb73f17a242e5f39b47940b6507df527de6ce5b1d04f0cfc2e |

También se ejecutó una selección de ejemplos del anexo Linux dentro de un directorio temporal: stat, ls, realpath, find, head, tail, wc, od, grep, sed, awk, sort/uniq, sha256sum, cp, cmp, diff, chmod, ps del proceso propio, procfs propio, df y du. Resultados/minipruebas correctos y limpieza realizada. Se comprobó la resolución de enlaces relativos Markdown y la estructura de las filas de los tres catálogos.

## Límites

No se dispone de Windows o PowerShell en el entorno de ejecución; el script .ps1, comandos CMD, administración AD DS y consultas nativas Windows **no fueron ejecutados**. La salida de hash esperada en Windows proviene del contenido idéntico definido, no de una ejecución Windows. El modelo DACL no es evaluación real del SO; el modelo POSIX solo calcula bits clásicos sin ACL, privilegios ni resolución de rutas. No se verificaron systemd activo, SELinux/AppArmor, servicios reales ni compatibilidad de todas las distribuciones. No se ejecutó la totalidad de los catálogos ni se instalaron herramientas. Los desafíos y soluciones ilustrativas no se sometieron a una suite separada.

Anexos: ejemplos de uso apoyados por manuales y documentación primaria, clasificación de lectura/cambio local/dependencia; deben verificarse con ayuda de la versión instalada. No se propusieron cambios en servicios, firewall, autenticación, registro, auditoría o contraseñas. No hay revisión independiente ni pilotaje con estudiantes. Pendiente aprobación editorial del titular.
