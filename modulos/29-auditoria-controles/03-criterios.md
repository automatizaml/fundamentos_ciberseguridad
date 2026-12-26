# 03. Criterios y taxonomía de requisitos

[Índice](README.md)

**Objetivo: construir criterios claros sin copiar normas ni afirmar certificación.**

## Desarrollo

El criterio debe identificar fuente, versión, alcance, requisito local, prueba y expectativa. Ejemplo C-ACL-01 «en staging v2, tenant a con rol reader obtiene su registro; b para A recibe DENY; invitado DENY». Fuente: política interna, referencia conceptual a OWASP ASVS 5.0.0. Un criterio propio no es un requisito oficial ni correspondencia automática. Para declarar conformidad con estándar se necesita texto autorizado, aplicabilidad, alcance y evaluación completos. El curso usa IDs A29 locales para no confundir con requisitos normativos.

Un criterio ambiguo «tener antivirus» no define eficacia: ¿versión, firmas, cobertura, alerta ante marcador benigno, error scanner, revisión? Puede dividirse. Evitar combinar 10 controles heterogéneos en uno que se marque por mayoría. Guardar versión y cambios de criterio antes de pruebas; si cambia por decisión legítima, registrar justificación y comparar evaluación anterior sin reescribir.

Matriz de trazabilidad: criterio C-01 → riesgo R-01 → activo api-a → métodos EXAMINE/TEST → test positivo P1 y negativo N1 → evidence_ref → resultado → hallazgo → retest. Si no hay referencia, no concluir. Un método puede no cubrir operación real, declarar límite.

## Práctica y referencias

Ejercicio: reescribir «backup diario» como criterio de restore, RPO, identidad y negativos. Referencia NIST 800-53A, OWASP ASVS.

[Fuentes oficiales](referencia/fuentes.md).
