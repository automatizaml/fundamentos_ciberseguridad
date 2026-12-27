# Talleres longitudinales (12)

Trabajar sobre LAB32 sintético. Cada entrega combina hipótesis, código/prueba, evidencia redacted, limitación, dueño y decisión. No usar infraestructura o información real.

| Taller | Reto | Entregable |
|---|---|---|
| 1 | definir producto y amenaza | DFD, inventario, requisitos, matriz roles |
| 2 | diseñar VPS y red | presupuesto, diagrama, límites, pruebas |
| 3 | ejecutar local y TLS | L01–L05, evidencia CA correcta/incorrecta |
| 4 | identidad | L06–L09, coste y expiración |
| 5 | autorización multitenant | L10–L11, negativos y positivo por rol |
| 6 | cifrado/DB | L12–L16, AAD, CAS, rollback, RLS plan |
| 7 | firma y RAG | L17–L20, versiones, filtro, supresión |
| 8 | evidencia | L21–L23, HMAC, SLO y privacidad |
| 9 | recuperación | L24–L26, restore, BIA, tabletop |
| 10 | supply chain | L27–L29, YAML, manifest, gate |
| 11 | staging candidato | L30–L32 y runbooks, pendientes sin inventar |
| 12 | defensa y release | dossier integrado, roadmap, presentación |

## Caso de taller 6
Dos editores disparan actualización desde expected_version=1, sólo una pasa; reproducir CAS y añadir test de fallo tras incremento. En PG candidato, describir efecto de WITH CHECK, owner y GUC, y demostrar por qué un pool sin reset es riesgo. Comparar SQLite y PG sin declarar equivalencia.

## Caso de taller 9
Snapshot previo a supresión, pérdida del servidor, ledger disponible pero no se sabe si es fresco. Restaurar sólo en temp/modelo; no abrir por intuición. Generar acta con evidencia de checksum, estado, RTO/RPO de escenario y pendiente de ledger actualizado. Paralelamente, ruta simulada a cliente/autoridad si aplicable según fecha.

## Caso de taller 12
Defender tres decisiones: si presupuesto de VPS es insuficiente, qué cambia; si proveedor gestiona KMS en otra jurisdicción, cómo se evalúa; si se descubre fallo de tenant después de release, cómo se pausa, preserva evidencia y remedia. Ningún contacto externo.
