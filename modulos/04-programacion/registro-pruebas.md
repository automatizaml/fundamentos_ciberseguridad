# Registro de pruebas — módulo 04

[Índice](README.md)

Fecha: 19-12-2026 (Chile). Entorno: Linux Debian 13 x86_64, CPython 3.12.16, Bash 5.2.37, Git 2.56.1. Python estándar, sin paquetes instalados para los laboratorios. Datos exclusivamente sintéticos, archivos temporales y sockets conectados localmente; no se usaron servicios de terceros.

| Verificación real | Resultado observado |
|---|---|
| python3 -m unittest discover -s tests -v | 34/34 casos aprobados (7 Inventario, 7 Log, 5 CSV, 5 Integridad, 6 Mensajes, 4 CLI) |
| inventario.py | 3 activos, AS-001 pide revisión |
| lector_logs.py | 3 observaciones por servicio; 2 errores backup y 1 portal; rechazos 7,8 |
| csv_json.py | 4 aceptados, por_tipo coincide, registros 4,5 rechazados |
| integridad.py | igual, distinto, ausente; suite también comprueba límite |
| mensajes.py | dos mensajes UTF-8 recibidos por par local; suite prueba truncado, longitud y UTF-8 inválido |
| analizador.py | retornos comprobados 0,1,3 y argumentos incorrectos 2 en suite/wrapper |
| bash -n codigo/ejecutar_revision.sh | sintaxis verificada |
| Bash con limpio 4/limpio 2/mixto 2/otro 2 | códigos 0,1,3,2; mensajes en stderr |
| 04-G (copia temporal sin cachés) | cambio controlado fullmatch→search: prueba falla retorno 1; restauración y suite retorno 0 |
| 04-H repositorio Git temporal | 2 commits; prueba inicial 0, cambio de umbral 1, contrato revisado 0; sin remoto, estado limpio |

En primera verificación del Git didáctico apareció reutilización de caché de bytecode al modificar un archivo del mismo tamaño dentro del mismo segundo. El resultado de prueba de regresión no cambió como se esperaba. Se corrigió la guía para partir de repositorio nuevo y ejecutar con Python -B desde la primera prueba (no genera caché). Se repitió el flujo completo con resultado 0→1→0. Es precisamente una lección sobre reproducibilidad, no se ocultó el fallo inicial.

## Limitaciones

No se dispone de PowerShell/Windows en entorno de ejecución; el wrapper .ps1 está preparado y documentado, **no ejecutado**. No se verificó macOS ni todas las versiones 3.10+. Los anexos contienen ejemplos de consulta y sintaxis, no se ejecutaron exhaustivamente. La prueba de sockets socketpair no estudia TCP de red externa, seguridad de protocolo, concurrencia ni plazos totales. Los datos se leen de archivos fijos y no están preparados para fuentes de producción; el parser CSV permite reportes parciales, el manifiesto tiene dos nombres y asume directorio controlado, el inventario usa reglas inventadas. No hay revisión independiente ni pilotaje del curso. El módulo fue aprobado editorialmente por Luciano Badilla el 19-12-2026.
