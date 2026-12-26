# 23. Auditoría de identidades y privilegios

[Índice](README.md)

**Objetivo: evaluar acceso efectivo y separación de responsabilidades.**

## Desarrollo

Inventario de identidades humanas, servicio, temporales, administradores y recuperación. Comparar derecho esperado con acceso efectivo (roles, herencia, ACL, condiciones y revocación) usando datos ficticios y credenciales de aula. Una role matrix declarada no prueba ausencia de bypass. Probar positivos necesarios y negativos (cruzado, invitado, revocado, rol expirado) sin cuentas reales. 

Permission_matrix compara claves de casos y booleanos expected/actual; over : derecho no previsto permitido; under : legítimo denegado; si conjunto distinto, GAP y missing/unexpected, no conclusión de cobertura. Una cuenta con privilegio admin puede no estar sujeta a RLS normal (PG superusers, BYPASSRLS y owner habitual), revisar rol del runtime. No crear privilegios elevados para ensayos.

Caso: app a read a true; read b esperado false, real true en fixture hipotético -> over. Prueba negativa indica fallo; no inferir que cliente real fue expuesto. Revisar también under para no romper negocio al corregir.

## Práctica y referencias

Ejercicio: compara matrices, quita fila y explica GAP. Referencias PostgreSQL 17 row security, M18/M20.

[Fuentes oficiales](referencia/fuentes.md).
