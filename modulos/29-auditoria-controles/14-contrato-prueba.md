# 14. Cómo escribir una prueba verificable

[Índice](README.md)

**Objetivo: redactar test reproducible con expectativa previa.**

## Desarrollo

Estructura: ID, criterio, scope, método, versión, precondición, datos ficticios, procedimiento, resultado esperado, evidencia y límite, stop/rollback. No formular expectativa después de ver resultado. Separar positivo (permitido funciona) de negativo (prohibido no ocurre) y error/unknown (no hay observación confiable). 

Test_verdict espera igualdad estricta de tipo y valor con evidencia ADMISSIBLE. DENY esperado y DENY observado = PASS; DENY esperado y OK = FAIL; evidencia STALE = UNKNOWN aún si coincide. True no equivale a entero 1 en contrato. En sistemas reales comparar código HTTP y cuerpo/respuesta, side effects y permisos; un 403 puede venir de WAF incorrecto sin probar política interna. Un test negativo de otro tenant exige identidad y recurso ficticios previamente confirmados.

Ejemplo: GET de documento A permitido por A, B denegado, invitado denegado, objeto inexistente NOT_FOUND. Confirmar no hay cambio de estado ni fuga de metadatos. Los mecanismos SQLite de aula sólo modelan capa app, no HTTP/RLS.

## Práctica y referencias

Práctica: completar ficha y ejecutar tres salidas. Referencias 53A, OWASP ASVS.

[Fuentes oficiales](referencia/fuentes.md).
