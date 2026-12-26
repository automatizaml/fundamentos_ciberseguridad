# Módulo 27 — Respuesta a incidentes, forense digital y restauración comprobada

**Parte VII · Operaciones defensivas · Versión 0.27 · Disponible para revisión**

[Curso](../../README.md) · [Programa](../../docs/programa.md) · [Anterior: 26](../26-siem-ids-ips/README.md)

## Propósito
Pasar de detección a respuesta verificable. Reconstruir hechos, preservar evidencia, contrastar hipótesis, elegir un punto de recuperación y demostrar que el servicio recuperado mantiene sus controles. Profundizar en SaaS multitenant, bases de datos y operaciones en VPS, particularmente Firmatraza, Deepquery, Odoo y Softland como casos de arquitectura, no activos evaluados.

Prerequisitos: redes, criptografía, sistemas, bases de datos, hardening, observabilidad, SIEM/SOC (módulos 05–26). Python 3 y SQL básico. La práctica local sólo necesita biblioteca estándar.

## Objetivos medibles
- Clasificar incidentes por impacto, confianza y visibilidad, gestionar expediente y proponer alcance con responsables y límites.
- Distinguir preservación/adquisición, origen, integridad, custodia, volatilidad, metadatos y formatos; detectar alteraciones en artefactos propios.
- Normalizar fuentes y tiempos, reconciliar deduplicación/conflicto, asociar por binding y ventana y separar hechos, hipótesis y unknown.
- Explicar recuperación lógica/física, coherencia entre sistemas, RPO/RTO, continuidad de WAL/LSN y restauración comprobada.
- Ejecutar backup SQLite real, con memoria y disco/WAL, replay transaccional, archive sintético y reconciliación por tenant; diseñar ensayos nativos de PostgreSQL/SQL Server.
- Diseñar gate de aceptación con pruebas positivas y negativas, privacidad, observabilidad, rollback y owner; producir borradores y retest, sin efectuar respuesta operativa.

## Flujo de trabajo

~~~mermaid
flowchart TD
    A[Señal y alcance] --> B[Triage y caso]
    B --> C[Preservar evidencia y contexto]
    C --> D[Normalizar y reconstruir cronología]
    D --> E[Contrastar hipótesis e impacto]
    E --> F[Proponer medidas autorizadas]
    F --> G[Restauración en destino de aula]
    G --> H[Verificar integridad y función]
    H --> I{Negativos, monitoreo, rollback y owner}
    I -->|No comprobados| J[HOLD y revisar brechas]
    I -->|Comprobados| K[Candidato a revisión]
    J --> E
    K --> L[Retest y lecciones aprendidas]
~~~

No es una secuencia universal; preservación, mitigación proporcional y comunicaciones pueden ir en paralelo bajo responsable. No activa controles, cambia DNS ni autoriza producción.

## Lecciones

1. [Respuesta a incidentes: de señal a recuperación](01-respuesta.md)
2. [Preparación: inventario, BIA, playbooks y responsables](02-preparacion.md)
3. [Clasificación por impacto, confianza y visibilidad](03-triage.md)
4. [Expediente, estados y controles de transición](04-flujo.md)
5. [Primeros minutos: estabilizar, preservar y escalar](05-primeros-minutos.md)
6. [Contención: proporcionalidad y límites de autorización](06-alcance.md)
7. [Dependencias, radio de impacto y orden de recuperación](07-dependencias.md)
8. [Forense digital y respuesta: pregunta, alcance, método](08-forense.md)
9. [Volatilidad, preservación y decisiones de adquisición](09-volatilidad.md)
10. [Integridad criptográfica: hash, manifiesto y anclaje](10-hashes.md)
11. [Copias verificadas y límites de adquisición física](11-adquisicion.md)
12. [Cadena de custodia: trazabilidad y límites de hash chain](12-custodia.md)
13. [Imagen binaria de aula, offsets y validación](13-imagen.md)
14. [Metadatos y tiempos de archivo: qué puede y qué no probar](14-metadata.md)
15. [UTC, desfase de reloj e incertidumbre temporal](15-tiempo.md)
16. [Contrato forense, procedencia y deduplicación](16-normalizacion.md)
17. [Reconstituir cronología sin inventar causalidad](17-timeline.md)
18. [Correlación de logs de aplicación, proxy y host](18-correlacion.md)
19. [Forense Linux: fuentes, journal y logs de servicio](19-linux.md)
20. [Eventos Windows y límites del XML de aula](20-windows.md)
21. [Evidencia cloud y contenedores: identidad, scope y control plane](21-cloud.md)
22. [Evidencia de aplicaciones y bases de datos](22-datos.md)
23. [Minimización, custodia, retención y compartición](23-privacidad.md)
24. [De observaciones a hipótesis refutables](24-hipotesis.md)
25. [Erradicación y reconstrucción limpia: criterios de confianza](25-erradicacion.md)
26. [Recuperación por objetivos: RPO, RTO y función crítica](26-recuperacion.md)
27. [Backup: full, incremental, diferencial y consistencia](27-backup.md)
28. [Backup SQLite real y WAL: evitar copia viva ingenua](28-sqlite.md)
29. [PostgreSQL: lógico, físico, WAL y PITR](29-postgres.md)
30. [SQL Server y Softland: estrategia de respaldo y retest](30-sqlserver.md)
31. [Restaurar archivos propios: TAR y verificación de miembros](31-archivos.md)
32. [Replay transaccional y recuperación a punto lógico](32-replay.md)
33. [Restauración multicomponente y reconciliación funcional](33-coherencia.md)
34. [Reapertura de servicio: gate, canario y rollback](34-aceptacion.md)
35. [Métricas de respuesta, recuperación y calidad de evidencia](35-metricas.md)
36. [Comunicación, escalamiento y hechos verificables](36-comunicacion.md)
37. [Acciones auditables, idempotencia y autorización](37-acciones.md)
38. [Postincidente: causa, contribuyentes y retest de eficacia](38-causa.md)
39. [Caso Firmatraza: sesión, firma y evidencia sin PII](39-firmatraza.md)
40. [Caso Deepquery: ACL, RAG, agentes y reconstrucción](40-deepquery.md)
41. [Caso Odoo y Softland: continuidad multiempresa](41-odoo-softland.md)
42. [Proyecto integrador: expediente, evidencia y restauración](42-proyecto.md)

## Laboratorios

Desde la raíz de este módulo, ejecutar sin privilegios. Se desarrollaron 33 mecanismos Python originales más utilidades demo y gate. Cada laboratorio tiene comando, salida observada, regresión y práctica independiente.

1. [Prioridad, confianza y visibilidad](laboratorios/01-triage.md) — 4 pruebas.
2. [Estados de expediente](laboratorios/02-casos.md) — 5 pruebas.
3. [Ventanas e incertidumbre temporal](laboratorios/03-utc.md) — 5 pruebas.
4. [Objetivos internos de respuesta](laboratorios/04-plazos.md) — 4 pruebas.
5. [Autorización separada](laboratorios/05-aprobacion.md) — 5 pruebas.
6. [Orden de recuperación](laboratorios/06-dependencias.md) — 4 pruebas.
7. [Manifiesto y evidencia criptográfica](laboratorios/07-huella.md) — 5 pruebas.
8. [Copia exclusiva y hash](laboratorios/08-adquisicion.md) — 5 pruebas.
9. [Cadena hash de custodia](laboratorios/09-custodia.md) — 5 pruebas.
10. [Estructura binaria de aula](laboratorios/10-imagen.md) — 4 pruebas.
11. [Metadatos del archivo](laboratorios/11-metadata.md) — 3 pruebas.
12. [Procedencia y normalización](laboratorios/12-eventos.md) — 5 pruebas.
13. [Deduplicación y conflicto](laboratorios/13-timeline.md) — 4 pruebas.
14. [Asociaciones por ventana](laboratorios/14-correlacion.md) — 4 pruebas.
15. [Interpretar log Linux de aula](laboratorios/15-linux_fixture.md) — 3 pruebas.
16. [Evento Windows sintético](laboratorios/16-windows_fixture.md) — 3 pruebas.
17. [Cambio cloud y ticket](laboratorios/17-cloud_fixture.md) — 4 pruebas.
18. [Proyección divulgable](laboratorios/18-privacidad.md) — 3 pruebas.
19. [Contraste de evidencia](laboratorios/19-hipotesis.md) — 4 pruebas.
20. [Medición RPO y RTO](laboratorios/20-rpo.md) — 3 pruebas.
21. [Secuencia de recuperación](laboratorios/21-cadena_backup.md) — 4 pruebas.
22. [Backup nativo en memoria](laboratorios/22-backup_sqlite.md) — 4 pruebas.
23. [Reaplicar eventos con rollback](laboratorios/23-replay.md) — 5 pruebas.
24. [Archivo TAR de aula](laboratorios/24-restore_files.md) — 4 pruebas.
25. [Reconciliar claves multitenant](laboratorios/25-tenant_restore.md) — 4 pruebas.
26. [Gate de aceptación](laboratorios/26-servicio.md) — 3 pruebas.
27. [Intervalos y denominadores](laboratorios/27-metricas.md) — 4 pruebas.
28. [Separar hechos e hipótesis](laboratorios/28-comunicacion.md) — 3 pruebas.
29. [Registro de decisión CAS](laboratorios/29-acciones.md) — 4 pruebas.
30. [Probar eficacia de acciones](laboratorios/30-causa.md) — 3 pruebas.
31. [Expediente cronológico y restore](laboratorios/31-integrador.md) — 5 pruebas.
32. [SQLite WAL en disco](laboratorios/32-restore_disk.md) — 4 pruebas.
33. [Conciliar unidades de negocio](laboratorios/33-reconciliacion.md) — 4 pruebas.

## Anexos técnicos
- [A — 66 invocaciones Python de demostración/clase](anexos/A-python-ejecutados.md).
- [B — 133 pruebas individuales, suite y gate](anexos/B-regresion.md).
- [C — 100 consultas de plataforma no ejecutadas](anexos/C-catalogo.md).
- [D — 69 recetas diagnósticas](anexos/D-recetas.md).
- [E — 38 verificaciones de staging pendientes](anexos/E-staging.md).
- [F — 8 talleres longitudinales](anexos/F-talleres.md).
- [H — 47 invocaciones CLI ejecutadas sobre fixtures](anexos/H-cli-ejecutados.md).
- [J — Playbook de respuesta](anexos/J-playbook-respuesta.md).
- [K — Guía forense](anexos/K-guia-forense.md).
- [L — PostgreSQL 17: backup, restore y PITR](anexos/L-guia-postgres.md).
- [M — SQL Server y Softland: backup, restore y comprobaciones](anexos/M-guia-sqlserver.md).
- [N — Comunicación y obligaciones en Chile](anexos/N-comunicacion-chile.md).
- [O — Plan de recuperación SaaS/ERP](anexos/O-plan-recuperacion-saas.md).
- [18 plantillas CSV](plantillas/README.md), [evaluación y soluciones](evaluacion.md), [glosario](glosario.md), [registro técnico](registro-pruebas.md).
- [33 fuentes primarias adicionales R835–R867](../../docs/referencias.md).

## Reproducibilidad

~~~bash
python3 -B -m unittest discover -s tests -v
python3 -B codigo/demo.py restore_disk
python3 -B codigo/demo.py replay
python3 -B codigo/integrador.py
python3 -B codigo/gate.py
~~~

Resultado de caso integrado: 9 entradas, 5 nuevas (tenant a:4), 1 duplicado, 1 conflicto, 2 rechazadas; 1 asociación. Hipótesis INSUFFICIENT, prioridad P2 y REVIEW por brecha. Backup SQLite: 3 filas, igualdad de consulta, integrity OK. Gate del servicio HOLD por controles no demostrados. WAL de disco: origen 3 filas tras backup y destino 2; integridad OK y SHA-256 del archivo restaurado. Suite: 133 pruebas aprobadas. 248 invocaciones directas registradas (201 Python y 47 CLI). Gate editorial/técnico: 33/71 PASA_LOCAL, 38/71 NO_EJECUTADO, PENDIENTE. Los dos gates son distintos: verificaciones de servicio y del contenido de aula.

Sin agentes, servicios nativos, cuentas, logs reales, adquisición física/memoria, PostgreSQL, SQL Server, Wazuh o Docker. Las consultas de referencia se prepararon sin ejecución nativa, requieren entorno propio autorizado y versión revisada. No se evaluó ni modificó infraestructura de AutomatizaML. Los plazos de ley se revisan con responsable jurídico, no con el código de plazos internos. [Seguridad](../../docs/seguridad-laboratorios.md).

**Siguiente unidad:** [módulo 28 — Malware y ransomware desde perspectiva defensiva](../28-malware-ransomware/README.md).
