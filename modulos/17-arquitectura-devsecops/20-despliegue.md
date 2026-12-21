# 17.20 — Liberación progresiva, migración y rollback como decisiones de arquitectura

[Índice](README.md) · [Laboratorio T](laboratorios/T-despliegue.md)

**Objetivo:** razonar sobre cuándo continuar, detener o investigar una liberación sin ejecutar despliegues.

Después de probar un artefacto, desplegarlo introduce condiciones nuevas: configuración, schema, datos, topología, rutas, identidades, capacidad y observabilidad. Promover por digest reduce deriva de código, pero no prueba equivalencia de entorno. Liberaciones progresivas (canary, blue-green, cohortes) buscan limitar exposición inicial y comparar indicadores, sin garantizar que el grupo inicial sea representativo. En un SaaS, migraciones de datos, cachés, índices y tareas asíncronas exigen plan de compatibilidad y recuperación. Revertir código no necesariamente revierte esquema o datos.

despliegue.py trabaja con contadores sintéticos, no solicitudes, métricas reales ni experimentos de carga. Ventana tiene solicitudes, errores, latencia p95 en ms e invariante de aislamiento. Umbrales de aula: al menos 100 solicitudes para evaluar, error como máximo 1% y p95 como máximo 250 ms; son valores ilustrativos, no estándares de producción. Compara errores por producto entero sin redondear porcentaje. Si falla aislamiento, DETENER incluso con muestra pequeña. Si falta compatibilidad de versión o restore verificado, NO_INICIAR. Solo en caso de muestra suficiente y límites se devuelve CANDIDATO_CONTINUAR (no autorización efectiva).

| Ventana sintética | Decisión |
|---|---|
| 200 solicitudes, 1 error, p95 150 | candidato a continuar |
| 200 solicitudes, 4 errores, p95 150 | revisar reversión |
| 10 solicitudes, 0 errores | muestra insuficiente |
| aislamiento falla | detener independientemente de agregados |

Una media de error baja no oculta una ruptura crítica de propiedad. Un p95 requiere método de observación y agregación correcto; no equivale al 95% de solicitudes aprobadas ni permite reconstruir distribución. El modelo recibe p95 precomputado y no calcula cuantiles. En producción definir baseline, distribución, SLO, población, horizonte, incertidumbre, costos de degradación, observación y quién decide. Comparar canary con un grupo adecuado puede distinguir un problema del cambio de uno preexistente. No asumir causalidad por coincidencia temporal.

## Cambio de esquema

La estrategia expandir→migrar→contraer busca permitir que lectores antiguos y nuevos compartan un esquema intermedio antes de retirar estructuras. No es una garantía de rollback: verificar semántica de ambos, datos pendientes, recuperación, impacto de volver a versión previa y límites de pérdida. El modelo no ejecuta migraciones ni restaura DB. El módulo 16 probó copia SQLite de memoria, no RTO/RPO operativo de un sistema real.

**Actividad:** prueba las fronteras exactas 100 solicitudes, 1 error, p95 250; después cambia un indicador y explica qué debe investigar un responsable. Redacta plan de recuperación simbólico sin desplegar. Referencias R255, R251, R292.
