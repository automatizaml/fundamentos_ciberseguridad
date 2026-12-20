# Registro de verificación técnica — Módulo 02

[Volver al módulo](README.md)

Fecha: 19-12-2026. Entorno de ejecución: Linux x86-64; CPython 3.12.16; compilador cc (Debian 14.2.0-19) 14.2.0. No se usaron dependencias externas, credenciales ni acceso a red en los laboratorios.

| Prueba real | Resultado |
|---|---|
| python3 -m unittest discover -s tests -v | 24 pruebas, 24 aprobadas (8 representación, 6 CPU, 6 memoria, 3 persistencia, 1 perfil local) |
| python3 codigo/representacion.py | Ambas endianidades, reducción a cero y rechazo de registro truncado |
| python3 codigo/cpu_simulada.py | Cinco pasos, RAM[0] = 12, detención |
| python3 codigo/memoria_virtual.py | VA 37 → PA 21 y PA 53; valores distintos; ejecución rechazada |
| python3 codigo/persistencia.py | Conservó versión 1 ante monto inválido; actualizó a versión 2 |
| python3 codigo/perfil_equipo.py | Linux, x86_64, punteros de 64 bits, little endian |
| cc -std=c11 -Wall -Wextra -Werror -pedantic codigo/bytes_c.c | Compilación sin advertencias ni errores |
| Ejecución del binario C | 78 56 34 12, reducción a 0 |

Reproduce desde el directorio del módulo. [Suite Python](tests/test_laboratorios.py). Los resultados de demostración completos están en los laboratorios. Los PID no son reproducibles como valor fijo.

Limitaciones: las simulaciones no ejecutan ISA reales ni verifican políticas del hardware; las pruebas de persistencia no simulan fallos físicos o concurrencia. Se verificó Linux con las versiones indicadas, no macOS, Windows ni todas las versiones Python 3.10+. Los desafíos son ejercicios adicionales para el estudiante. No hay revisión técnica independiente ni pilotaje con estudiantes. Estado editorial: aprobado por Luciano Badilla el 19-12-2026.
