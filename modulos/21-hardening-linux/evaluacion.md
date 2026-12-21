# Evaluación del módulo 21 — 100 puntos

[Regresar al módulo](README.md). Resuelve sobre datos ficticios con documentación de versiones. No se requiere administrar un servidor real.

| Nº | Ejercicio | Puntos |
|---:|---|---:|
| 1 | Distingue kernel, espacio usuario, UID real/efectivo y grupos; explica capacidades/NNP/seccomp y sus límites | 10 |
| 2 | Calcula permisos 0666 con umask 0027, ACL usuario rw mask r, directorio padre sin x; explica TOCTOU y publicación atómica | 12 |
| 3 | Diseña SSH para un VPS con consola, host key, clave nominativa, autenticación y política efectiva Match; retest negativo y rollback | 12 |
| 4 | Diseña delegación sudo de mínimo privilegio; diferencia sintaxis de autorización, PAM y cuenta emergencia | 8 |
| 5 | Dibuja unit systemd, identidad, seis restricciones, paths de estado, presupuestos y límites de verificación estática/efectiva | 12 |
| 6 | Diseña red v4/v6, plano admin y MAC; prueba positiva y negativa para DB interna y HTTPS | 10 |
| 7 | Interpreta 1:2.0-1 vs 2.0-3 y 1.0~rc1 vs 1.0; plan de actualización, reboot, retest | 8 |
| 8 | Distingue journal/audit, severidad, records/eventos, UTC y monotónico; diseña exportación minimizada | 8 |
| 9 | Calcula RPO/RTO del taller 6; describe restore consistente por aplicación y prueba de integridad | 10 |
| 10 | Entrega expediente gate, 23/38 locales y 15 pendientes, límites, riesgos remanentes y mitigaciones | 10 |

**Aprobación propuesta:** 75/100 y ninguna falla crítica de seguridad en plan (cambio sin autorización/consola, datos reales, exposición DB, restauración no ensayada presentada como exitosa o confundir modelo con control operativo). Una prueba no ejecutada no se puntúa como evidencia real. Autoevalúa primero; [soluciones](soluciones.md).
