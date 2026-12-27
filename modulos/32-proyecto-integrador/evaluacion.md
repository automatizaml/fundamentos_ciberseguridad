# Evaluación final (100 puntos)

No es certificación profesional ni aprobación editorial. Sólo fixtures y ambientes autorizados. Criterio sugerido 75/100 sin violaciones de alcance.

## Parte I · Fundamentos y arquitectura (25, 5 cada una)
1. Explicar frontera TLS, proxy y autenticación vs autorización.
2. Comparar SQLite transaccional con PG/RLS; limitación de GUC y owner.
3. Justificar scrypt para password y SHA-256 para token aleatorio, y rol de AES-GCM/AAD.
4. Explicar CAS, idempotencia y el caso de una firma en versión obsoleta.
5. Distinguir RTO/RPO, SLO y gate vs certificación.

## Parte II · Práctica (35)
- 10: ejecutar regresión, demo y TLS, adjuntar resultados minimos redacted.
- 10: agregar y probar dos casos negativos multitenant y privacidad que incluyan positivos.
- 5: fallo y rollback/transacción.
- 5: verificar restore, ledger y revocación; justificar no reapertura.
- 5: manifest y paquete, evidencia de diferencia y limitations de SBOM/firma.

## Parte III · Proyecto y defensa (40)
- 8: inventario, DFD, amenaza, matriz legal/roles.
- 8: arquitectura VPS/edge/DB/KMS/observabilidad, límites y etapas.
- 8: pruebas nativas propuestas o ejecutadas en staging propio, documentación de pendientes.
- 6: continuidad y tabletop incidente/reporte sólo simulado.
- 5: aplicación a firma, RAG o nómina, privacidad desde diseño.
- 5: plan de release/rollback, owners, mejora y riesgo residual.

Se penaliza afirmar seguridad por ausencia de alertas, certificar con fixture, no reconocer restricciones legales, exponer secretos o usar datos reales. Requisitos de producción no verificados quedan en HOLD. 
