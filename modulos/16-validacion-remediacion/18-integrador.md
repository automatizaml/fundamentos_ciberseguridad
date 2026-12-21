# 16.18 — Caso integrador: portal documental multitenant

[Índice](README.md) · [Laboratorio Q](laboratorios/Q-integrador.md)

**Objetivo:** aplicar el ciclo contrato, observación, evidencia, regresión y límite de conclusión en una sola aplicación didáctica.

## Arquitectura del ejercicio

```mermaid
flowchart TD
    F[Fixture de identidad] --> P[Portal.operar]
    P --> V[Validar id]
    V --> T[Transacción SQLite memoria]
    T --> Q[Buscar por tenant + id]
    Q --> A[Política por sujeto y recurso]
    A -->|autoriza| S[Estado + versión]
    A -->|deniega| D[Respuesta genérica + evento]
    S --> C[UPDATE condicionado + evento]
    C --> T2[COMMIT o ROLLBACK]
    T2 --> R[Respuesta]
    D --> R
    R --> O[Oráculo independiente]
    T2 --> O
    O --> E[Observación + manifiesto]
```

No hay servidor HTTP, endpoints remotos, login, secretos ni red. La única base real es SQLite en memoria. El fixture de identidades contiene cinco sujetos, documentos de A y B incluyendo colisión D-1, tres filas en total. El sistema de funciones es una demostración del control, no software de firma, nómina, RAG ni producto desplegable. El parser JSON, las cuotas, la idempotencia, la caché y la compuerta de liberación son prácticas separadas; no están integradas en Portal.

## Secuencia de integración

| Caso | Decisión y efecto previsto |
|---|---|
| C-01 | lector CLARA no lee borrador A/D-1 |
| C-02 | DANI lee su propio B/D-2 |
| C-03 | ANA no lee B/D-2 desde A |
| C-04 | ANA envía A/D-1, v1→v2 |
| C-05 | BETO intenta con versión obsoleta, 409 |
| C-06 | fallo de aula tras UPDATE, 503 y rollback |
| C-07 | BETO aprueba con versión v2, v3 |
| C-08 | CLARA lee documento aprobado de A |
| C-09 | ELI inactivo no archiva |
| C-10 | BETO archiva, v3→v4 |
| C-11 | CLARA ya no lee archivado |
| C-12 | DANI lee B/D-1, que conserva estado y contenido |

El integrador define respuestas esperadas completas, delta de filas, cambios específicos por caso, número de eventos y contenido del evento. El resultado de C-06 exige que ni la tabla documento ni la de eventos cambien. Las pruebas no miden latencia, fuga lateral, estado de otros servicios, concurrencia ni autorización real. VERIFICADO_LAB, si se utiliza con una baseline efectivamente observada, sigue siendo una conclusión acotada, no cierre empresarial.

## Cómo interpretar el resultado

La ejecución local observada de lab-v2 produce 12/12 contratos aprobados, además de la suite unitaria. Las tres filas finales son A/D-1 archivado v4, B/D-1 aprobado v1 y B/D-2 borrador v1. El manifiesto registra cada caso y un hash de sus observaciones. Si un caso previo falla, otros pueden fallar por dependencia de la secuencia: conservar causalidad, no contar cada falla como una vulnerabilidad independiente. El integrador no se detiene al primer dictamen FALLA, pero una excepción técnica aborta la ejecución; el resultado no debe presentarse como plan completo.

Los 12 casos cubren propiedades deliberadas. Completar una matriz de roles/estados es distinto de probar un flujo secuencial real. Los métodos aislados y la integración se complementan. La práctica de respaldo comprueba copias de memoria, no recuperación operacional del portal completo. Los controles aún no integrados deben considerarse pendientes si se diseña una aplicación auténtica.

## Entrega

Generar un expediente en la carpeta local temporal o conservar salida de terminal sin información reservada. Adjuntar el listado de requisitos, resultados con revisión, oráculo de contenido, regla de comparabilidad, estrategia de recuperación, límites, casos no cubiertos y decisión de candidato. Utilizar plantillas y evaluación. Formular tres controles adicionales para un portal documental auténtico y definir evidencia necesaria para validarlos posteriormente.

Referencias: R255–R269; módulos 13–15. La verificación de seguridad profesional exige un ámbito autorizado y pruebas de implementación real.

## Extensión: expediente comparativo

[Laboratorio R](laboratorios/R-expediente.md) incorpora tres observaciones históricas simuladas que incumplen contratos de auditoría/tensión transaccional. El programa expediente.py compara esas etiquetas con las observaciones actuales de C-01/C-03/C-06 y obtiene tres dictámenes DEMOSTRACION. La regresión actual pasa, pero restore operativo y monitoreo no se ejecutaron, revisión humana bloqueada y retest pendiente; la compuerta devuelve PENDIENTE. Conservar este resultado en el informe. No presentar la igualdad simbólica de revisión como hash de un build.
