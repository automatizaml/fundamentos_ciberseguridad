# Evaluación — 100 puntos y soluciones

Resolver con casos inventados, sin pruebas de sistemas reales. Umbral 75/100 si no hay errores críticos (fuera de ámbito, evidencia inventada, certificación falsa, divulgación privada).

| Tema | Puntos | Pregunta |
|---|---:|---|
| Alcance | 10 | Diseña autorización con tenant, activo, método, expiración y conflicto de interés. |
| Métodos | 10 | Backup: distingue examen, entrevista y prueba; diseño/implementación/operación. |
| Muestreo | 10 | 30 elementos sin falla: límite unilateral 95% y condiciones. |
| Evidencia | 10 | Hash igual, versión distinta y timestamp antiguo: conclusión. |
| Tests | 10 | expected DENY/observed OK admisible y expected DENY/observed DENY STALE. |
| Métricas | 15 | Caso 2 PASS,2 FAIL,1 PARTIAL,1 UNKNOWN: denominadores. |
| Hallazgo | 10 | Describe condición, criterio, ref, potencial impacto, owner. |
| Restore | 10 | SQLite 2 destino, 3 origen; qué demuestra y qué no. |
| Retest | 10 | Versión nueva, positivo PASS y negativo omitido; decisión y excepción. |
| Gate | 5 | Críticos 02 FAIL,04 PARTIAL,06 FAIL y owner falta. |

## Soluciones
1. Scope propio, datos ficticios, fecha, métodos permitidos, owner distinto, STOP; PLAN_ONLY no autenticación real.
2. Catálogo/config/examen; proceso y autoridad/entrevista; restore y consultas/test. Implementación no prueba eficacia.
3. 1-0,05^(1/30)=9,5%; modelo Bernoulli independiente aleatorio, no generalizar dirigida.
4. Igualdad de bytes respecto referencia, no origen ni actualidad; evidencia STALE o REVIEW, no PASS.
5. FAIL, UNKNOWN.
6. 6 aplicables; cobertura 4/6=66,7%; PASS aplicables 2/6=33,3%; PASS concluyentes 2/4=50%.
7. Ejemplo F-01 revocación expected DENY/fallo declarado en fixture, impacto potencial, no real, owner identidad, evidencia nueva necesaria.
8. Snapshot consistente del motor y consulta exacta; no independencia, RLS, otros motores ni servicio.
9. PARTIAL → OPEN; excepción requiere autoridad, compensatorio y vigencia, no convierte a PASS.
10. HOLD; no certificación. Retest y aprobación formal.

Rúbrica: 50% evidencia y resultado, 30% explicación, 20% límites. 
