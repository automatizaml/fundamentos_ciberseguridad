# J. Metodología de auditoría reutilizable

Esta guía aplica métodos de evaluación de NIST SP 800-53A Rev5 (actualización 5.2.0 a comprobar) y pruebas técnicas bajo alcance de 800-115. Criterios A29 son originales, no equivalencia certificada con NIST, CIS, ASVS o ISO.

## 1. Preparación
Definir propósito: evaluar control en versión y entorno concretos, no certificar toda organización. Autoridad y reglas de compromiso: tenant/asset/environment, credenciales ficticias de aula, métodos, fechas, límites, dueño, aprobador, stop, procedimiento para incidentes, privacidad, revisión independiente. No evaluar dominio real ni recursos fuera de alcance. Usar [plantillas](../plantillas/README.md). Modelar inventario y matriz: criterios versionados, fuente, riesgo, pruebas e información privada. Separar criterios excluidos de NA justificado y aprobado. 
## 2. Criterios y programa
| Criterio local | Expectativa | Método | Evidencia y límite |
|---|---|---|---|
| A29-01 | lectura positiva, negativo tenant | examinar/test | resultados a/b, scope; SQLite app modelo, no PG RLS |
| A29-02 | revocación DENY y positivo permitido | examinar/test | versión y estado IdP de aula; no ejecutado nativo |
| A29-03 | snapshot exacto e integrity | test | SQLite, no DB real ni función SaaS |
| A29-04 | copia desde dominio independiente, restore | entrevista/examen/test | evidencia backup y recuperación separada; falta independencia |
| A29-05 | salud de log/coverage demostrada | examen/test | fuente, heartbeat, ventana; unknown |
| A29-06 | upload gate no libera ante error | test/examen | scanner y autorización, casos negativos; fixture FAIL |

Cada criterio incluye positivos/negativos cuando pertinentes. Congelar fecha y version. Identificar requisitos normativos reales sólo con versión/texto autorizado y autoridad de aplicabilidad; no declarar conformidad ISO ASVS o CIS. Para muestras: universo, identificación única, fecha y selección documentada, cuotas; criterios críticos deben tener evidencia suficiente. Muestreo dirigido no permite extrapolar tasa. Si hay 0 fallos de 30 Bernoulli independientes, límite unilateral 95% ~9,5%; no asumir condiciones si selección no aleatoria.

## 3. Ejecutar y conservar
Sólo sobre aula: verificar identidad y versión, resultado esperado antes, ejecutar test, guardar mínimo de evidencia (ref, hash, timestamp offset, método, scope). Si error o falta evidencia, UNKNOWN; negativo observado contrario al criterio = FAIL. No usar un método si falta autorización o versión. No alterar criterios después para aprobar. No incluir tokens, PII, contraseñas, archivo privado o documento firmado. Mantener hash y referencia en expediente privado. 
Triangular examen, entrevista y prueba: config de control no prueba que funciona, entrevista aporta contexto, prueba debe tener expected/observed. Registrar limitación de cobertura/fecha, evitar confundir modelos con nativo.

## 4. Consolidar y comunicar
PASS requiere todos tests requeridos; FAIL si falla válida; PARTIAL si positivos y falta complemento; UNKNOWN sin evidencia concluyente; NA sólo justificación aprobada. Dashboard: cobertura y aprobación aplicable/concluyente con denominadores. Caso 2 PASS/2 FAIL/1 PARTIAL/1 UNKNOWN -> 4/6 cobertura, 2/6 aplicable, 2/4 concluyentes. Críticos no aprobados -> HOLD. Revisar severidad e impacto, no certificar por promedio.
Hallazgo: criterio/condición/evidencia/impacto, causa si demostrada, recomendación concreta, owner y fecha. Riesgo residual o excepción separada, no convertir FAIL a PASS. 
## 5. Retest
Versión nueva con scope idéntico, prueba original y negativos/positivos pertinentes, regresión, evidencia nueva y owner. CLOSED_CANDIDATE es revisión, no cierre automático. Si falta prueba, OPEN. Mantener histórico de criterio y retest. No ejecutar cambios reales desde curso.
