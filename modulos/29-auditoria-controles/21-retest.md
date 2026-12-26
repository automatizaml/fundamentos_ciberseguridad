# 21. Retest, eficacia y cierre de hallazgos

[Índice](README.md)

**Objetivo: comprobar que una corrección produjo efecto y no regresión.**

## Desarrollo

Retest utiliza el mismo objetivo y scope, versión nueva o cambio inequívoco, evidencia nueva, prueba que falló y positivos/negativos relacionados. No se trata sólo de confirmar que cambio está en Git. Si criterio cambia, no comparar como si fuera igual. Una corrección puede afectar permisos legítimos o desempeño, probar regresiones. En caso de cambio de configuración sin versión, registrar identificador de cambio; el modelo usa version como proxy y exige diferente.

El código retest valida criterio, activo, tenant, ref y versión. Si resultados requeridos pasan y aprobación True, CLOSED_CANDIDATE, no cierre automático. Falta negativo → OPEN. Si version anterior → HOLD_EVIDENCE; scope equivocado → WRONG_SCOPE. Reportar resultados iniciales y retest separados. 

Ejemplo: al corregir revocación, probar sesión revocada DENY y usuario autorizado OK; además otro tenant no accede y logs no exponen secretos. Owner revisa riesgo residual. Si no puede probar con IdP de aula, NO_EJECUTADO, no cerrar.

## Práctica y referencias

Ejercicio: modifica AFTER para omitir negativo y razona. Referencia NIST 800-53A, M16.

[Fuentes oficiales](referencia/fuentes.md).
