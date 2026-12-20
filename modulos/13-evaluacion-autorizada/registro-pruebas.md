# Registro técnico de pruebas — 20 de diciembre de 2026

[Volver al módulo](README.md).

- Entorno: Linux x86_64, Python 3.12.16, biblioteca estándar, SQLite 3.55.0 enlazado por sqlite3; Bash y utilidades POSIX locales. No hubo instalación de dependencias.
- Se ejecutaron 129 pruebas `python3 -B -m unittest discover -s tests -q`, sin saltos; ejecución de referencia: `Ran 129 tests in 0.010s / OK`. Tiempo de una ejecución, no benchmark. En ejecución inicial de suite había un error en el test de cierre SQLite (cerraba dentro de contexto de transacción); se corrigió el test con cierre en finally y se repitió la suite satisfactoriamente.
- Se ejecutaron 17 programas autónomos de código y sus 17 bloques de aserciones guiadas; cada filtro de clase reportó número positivo de pruebas, todos OK. Las 177 expresiones de anexos A–C se evaluaron en namespace de preparación reproducible (58+57+62). Los 107 comandos del anexo D dieron rc 0, y filtros unittest ejecutaron al menos un caso. Se registran outputs o estados; una prueba negativa aprobada significa que el rechazo esperado ocurrió.
- 18 lecciones, 8 plantillas, 26 recetas; no se testeó uso jurídico de plantillas, tiempos de estudio ni otros SO.

| Área | Evidencia y alcance |
|---|---|
| Autorización y revisión | Permiso exacto, exclusión, ventana semiabierta, suspensión, rechazo de propuesta obsoleta o no aprobada. Solo IDs/booleans de aula. |
| Flujos y matriz | Diferencias de conjuntos de controles, IDs duplicados, casos sin evidencia, builds obsoletas, no aplicables justificados. |
| Muestreo | N100/D5/alfa0,05 mínimo n45, P≈0,046206, n44 excede; N100/D1 mínimo95. Semilla determinista de aula. |
| Oráculos y guardia | 403 con efecto falla; 503 indeterminado; ocho reservas concurrentes con un cupo, una aceptada; latencia y reloj enclavan parada. Reloj y salud inyectados, lock solo de un proceso, no asigna tokens de reserva ni cancela operaciones. |
| Evidencias | Digest, modificación, faltante/adicional rechazados; esquema fijo; no se autentica origen ni se persiste. |
| Configuración/triage | Tipos estrictos y ausentes, precisión 1/12 con 9 TP y 99 FP, agrupación por build conservando observaciones. |
| HTTP | Servidor HTTP local efímero y cliente fijo, 3 GET por perfil. Antes T1 pasa T2/T3 fallan (cabecera de política ausente) estados 200/200/403; después 3 pasan, mismos estados. Solo fixture, sin TLS/identidad real, caché intermedia ni carga. |
| SQLite | Filas sintéticas LAB-A D1, LAB-B D1/D2; edición propia cambia 1, otro tenant intacto; A/D2 modifica 0 y snapshot idéntico. Base en memoria, 403 semántico no HTTP, sin PostgreSQL/RLS ni seguridad de conexión real. |
| Prioridad e historial | Contextos sintéticos, detección de EPSS desactualizado, candidato distinto de confirmación; retest independiente por ID, build, evidencia y control; inconcluso no cierra, regresión reabre. |
| Métricas y exportación | Corte anterior a cierre, Wilson 0/30≈0,1135 en límite superior, CSV y JSON equivalentes; rechaza ID con fórmula. No sanitización general de texto libre. |
| Integrador | B1 2/2 concluyentes, pasa 1/2; B2 2/2 concluyentes pasa 2/2; 4 objetos, cierre H1 para B2. Determinista; no ejecuta red/DB. |

Sin conexión externa, escaneo, explotación, prueba contra terceros, captura, carga, cambios del sistema o servicios reales. Los materiales son modelos defensivos de evaluación y no un marco de autorización ejecutable ni dictamen profesional. Los IDs de actores son de aula; sin firma, IAM, control multiworker o autenticación real. La memoria no tiene garantía de eliminación forense. Las estadísticas requieren sus supuestos; las prioridades son una política local ilustrativa, no CVSS ni recomendación universal.

Repetir la suite desde el módulo; si falta precondición, marcar indeterminado. Para una revisión real se requiere definición de alcance y evaluación independiente de diseño/entorno.
