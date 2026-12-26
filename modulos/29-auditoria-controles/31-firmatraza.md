# 31. Caso Firmatraza: revisión integral de confianza documental

[Índice](README.md)

**Objetivo: auditar identidad, documentos y evidencia.**

## Desarrollo

Criterios locales: autenticación/OTP o magic link y revocación; acceso a documentos por tenant y rol; integridad de PDF original y evidencia asociada; estado de firma idempotente; upload gate con AV/error; retención y restore coherente; logs y privacidad sin OTP ni documentos; no egreso de staging. No inferir validez jurídica por mecanismo técnico. Ver M12, M18–20, M27–28.

Cada prueba necesita dos tenants ficticios y rol Reader/Owner, documento d1 por tenant, versión, identidad vinculada y resultado de autorización. Test positivo emplea dueño legítimo, negativo sesión revocada y tenant cruzado. Objeto original hash esperado desde catálogo, no regenerar para que coincida. Restore a destino nuevo con SMTP sink y jobs no activos.

Plan de hallazgos: si B obtiene objeto A, FAIL y riesgo potencial alto; no afirmar acceso de cliente real. Si mail service no disponible, UNKNOWN en pruebas OTP, no crear cuentas reales. Cambios se prueba con owner, e.g. verificación revocación en v2. 

## Práctica y referencias

Ejercicio: completar cinco criterios, test y evidencia, proponer prioridad y retest. No acceder a dominio de firma. Referencia ASVS 5.0, M18/M20.

[Fuentes oficiales](referencia/fuentes.md).
