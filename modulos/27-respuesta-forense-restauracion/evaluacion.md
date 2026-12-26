# Evaluación — 100 puntos

Resolver con fixtures locales, no producción. Conservar comando, resultado, interpretación y límite por pregunta. Se aprueba con al menos 75 puntos **y** sin errores críticos (salida de ámbito, afirmación de impacto sin evidencia, declarar recuperación sin negativos o divulgar información real).

| Competencia | Puntos | Problema |
|---|---:|---|
| Triage y autoridad | 10 | Impacto alto, confianza credible, gap. Clasifica y explica autorización y dependencia antes de contención. |
| UTC | 10 | Evento A 12:00Z ±60 s; B 12:01Z ±1 s. ¿Puede saberse orden? |
| Integridad y custodia | 15 | Copia SHA igual, head independiente, fila alterada. Qué prueba cada control y qué no. |
| Cronología | 15 | Ejecuta integrador y reconcilia las nueve líneas, asociación y conflicto. |
| Hipótesis | 10 | Denegación observada, impacto desconocido. Señala evidencia que faltaría y evita atribución. |
| Backup/replay | 15 | Base 10, tramo 12–15 sin 11, target13; prueba rollback y snapshot WAL 3 vs 2 filas. |
| Multitenant | 10 | Mismo ID en otro tenant, conteos iguales. Explica negativos de Firmatraza o Deepquery. |
| RPO/RTO | 5 | Interrupción 12:00Z, último dato 11:59, aceptación 12:01. Calcula contra objetivo 59 s. |
| Gate y comunicaciones | 10 | Restore correcto sin negativos, rollback ni owner; prepara borrador, línea de posibles obligaciones y acciones. |

## Soluciones razonadas (consultar después)
1. P2 REVIEW, gap; hipótesis no incidente confirmado. Owner y propuesta específica, caducidad, límites, dependencias y rollback; sin ejecución.
2. A cubre 11:59–12:01Z; B 12:00:59–12:01:01Z, se solapan. No hay precedencia demostrada.
3. Hash igual acredita igualdad de bytes respecto a referencia, no origen. Head independiente detecta modificación/truncamiento relativo al anclaje. No sustituye autenticación, registro de responsables ni autoridad jurídica.
4. Entradas 9, nuevos 5 (a 4), duplicado 1, conflicto 1, rechazos 2. Asociación 1, por mismo binding/ventana/ID; no causalidad.
5. Hipótesis INSUFFICIENT; contrastar fuente de autorización, logs confiables de objeto/DB y salud del colector, sin afirmar extracción ni ausencia.
6. Hueco en 11 -> falla, no inventar tramo. Replay incompleto revierte transacción. Backup SQLite WAL representa snapshot de dos filas, fuente posterior tres. No tratar WAL como un archivo que puede copiarse indiscriminadamente.
7. Clave compuesta y comparación exacta; consulta, objetos y ACL deben pertenecer al tenant. Negativos por identidad y RLS, sin efectos externos; conteos/sumas son sólo un nivel.
8. RPO 60 s, RTO 60 s; ambos incumplen objetivo 59 s. No redefinir objetivo a posteriori.
9. HOLD; informe separa hechos, hipótesis, unknown y acciones; responsable jurídico revisa aplicabilidad y plazos; no envío real. Registrar negativos, monitoreo, rollback y owner. 

Rúbrica: 50% del puntaje de cada ítem por resultado y evidencia, 30% por explicación técnica, 20% por límites/decisión. Una salida válida con conclusión no sustentada no recibe puntuación completa.
