# Módulo 29 — Auditoría técnica y evaluación de controles

**Parte VIII · Profesión · Versión 0.29 · Disponible para revisión**

[Curso](../../README.md) · [Programa](../../docs/programa.md) · [Anterior: módulo 28](../28-malware-ransomware/README.md).

## Propósito
Pasar de implementar controles a demostrar con evidencia qué funciona, qué falla, qué no ha sido verificado y qué se debe corregir. Orientado a autoevaluación técnica y consultoría; no auditoría certificada, pentest ni evaluación de activos reales. Fundamentado en NIST SP 800-53A, CSF 2.0, CIS Controls v8.1, ASVS 5.0.0 e ISO 19011:2026 ficha pública, con criterios originales.

## Objetivos medibles
- Definir alcance autorizado, rol independiente, criterios y aplicabilidad, distinguir examen, entrevista y prueba.
- Diseñar población/muestra/estratos, demostrar incertidumbre estadística y no generalizar pruebas dirigidas.
- Registrar evidencia versionada, origen, hash, cadena de registros, minimización y criterios de admisibilidad.
- Redactar pruebas positivas y negativas, establecer PASS/FAIL/PARTIAL/UNKNOWN/NA, visualizar cobertura y aprobación separadas.
- Formular hallazgos, priorización, remediación, fechas, excepciones, revisión y retest.
- Comprobar mecanismos reales de aula de acceso por tenant, snapshot SQLite y CAS/rollback; diseñar programa de auditoría SaaS/ERP y reporte técnico/ejecutivo.
- Mantener HOLD frente a críticos no verificados y no presentar evaluación como certificación.

~~~mermaid
flowchart TD
 A[Objetivo y alcance] --> B[Criterios y matriz]
 B --> C[Examinar entrevistar probar]
 C --> D[Evidencia y expected observed]
 D --> E[Veredicto y cobertura]
 E --> F[Hallazgos y prioridad]
 F --> G[Plan de acción autorizado]
 G --> H[Retest y regresión]
 H --> I{Críticos y owner}
 I -->|No| J[HOLD y acciones pendientes]
 I -->|Sí| K[Candidato a revisión]
 J --> F
~~~

## Ruta
Fundamentos 01–08; evidencia/estadística 09–16; hallazgos y controles 17–27; aplicación e informe 28–35. Reutiliza prácticas nativas de módulos anteriores sólo en staging propio autorizado; esta unidad no las ejecuta.

## Lecciones

1. [Qué significa auditar la seguridad](01-auditoria.md)
2. [Riesgo, objetivo, control y evidencia](02-control.md)
3. [Criterios y taxonomía de requisitos](03-criterios.md)
4. [NIST CSF 2.0, 800-53/53A, CIS e ISO](04-marcos.md)
5. [Independencia, ética y autorización](05-independencia.md)
6. [Alcance, inventario y matriz de aplicabilidad](06-alcance.md)
7. [Examinar, entrevistar y probar](07-metodos.md)
8. [Diseño, implementación y eficacia operacional](08-diseno-operacion.md)
9. [Población, muestra y selección reproducible](09-muestra.md)
10. [Muestreo estratificado y criticidad](10-estratos.md)
11. [Cero fallas en muestra no significa cero riesgo](11-incertidumbre.md)
12. [Evidencia suficiente, pertinente y confiable](12-evidencia.md)
13. [Manifest, hash y custodia de evidencias](13-integridad.md)
14. [Cómo escribir una prueba verificable](14-contrato-prueba.md)
15. [PASS, FAIL, PARTIAL, UNKNOWN y NA](15-veredictos.md)
16. [Indicadores de auditoría y denominadores](16-metricas.md)
17. [Construcción de un hallazgo sólido](17-hallazgos.md)
18. [Severidad técnica, impacto empresarial y prioridad](18-prioridad.md)
19. [Remediación, SLA interno y due dates](19-plan-accion.md)
20. [Excepciones, compensatorios y aceptación de riesgo](20-excepciones.md)
21. [Retest, eficacia y cierre de hallazgos](21-retest.md)
22. [Auditoría de configuración y baseline](22-config.md)
23. [Auditoría de identidades y privilegios](23-iam.md)
24. [Activos, versiones y dependencias auditables](24-inventario.md)
25. [Prueba de contrato de acceso multitenant real de aula](25-saas.md)
26. [Auditoría de continuidad y restauración](26-backup.md)
27. [Registro transaccional de evaluación y cierre](27-ledger.md)
28. [Auditoría de VPS Linux, Docker y red](28-infra.md)
29. [Auditoría de detección, logs y respuesta](29-detect.md)
30. [Informe ejecutivo, informe técnico y evidencias](30-informe.md)
31. [Caso Firmatraza: revisión integral de confianza documental](31-firmatraza.md)
32. [Caso Deepquery: auditoría RAG y agentes](32-deepquery.md)
33. [Caso Odoo y Softland: auditoría de ERP y datos laborales](33-erp.md)
34. [Gate de auditoría y criterio de cierre](34-gate.md)
35. [Proyecto integrador: auditoría de extremo a extremo](35-proyecto.md)

## Laboratorios

26 mecanismos en cinco programas de contenido (plan, evidencia, evaluacion, controles, integrador), más demo y gate. Python estándar, SQLite propio, datos ficticios.

1. [Alcance de evaluación](laboratorios/01-scope.md) — 5 pruebas.
2. [Matriz criterios-activos](laboratorios/02-matrix.md) — 3 pruebas.
3. [Muestra reproducible](laboratorios/03-sample.md) — 4 pruebas.
4. [Muestreo estratificado](laboratorios/04-stratified.md) — 3 pruebas.
5. [Límite superior binomial](laboratorios/05-zero_upper.md) — 4 pruebas.
6. [Plazos internos y backlog](laboratorios/06-deadline.md) — 3 pruebas.
7. [Integridad de evidencia](laboratorios/07-manifest.md) — 4 pruebas.
8. [Admisibilidad contextual](laboratorios/08-admissible.md) — 5 pruebas.
9. [Evidencia divulgable limitada](laboratorios/09-minimize.md) — 3 pruebas.
10. [Cadena de registro](laboratorios/10-chain.md) — 4 pruebas.
11. [Veredicto de prueba](laboratorios/11-test_verdict.md) — 4 pruebas.
12. [Estados de control](laboratorios/12-control_verdict.md) — 5 pruebas.
13. [Indicadores con denominador](laboratorios/13-dashboard.md) — 4 pruebas.
14. [Prioridad cualitativa](laboratorios/14-priority.md) — 3 pruebas.
15. [Hallazgo válido como estructura](laboratorios/15-finding.md) — 3 pruebas.
16. [Retest y candidato de cierre](laboratorios/16-retest.md) — 6 pruebas.
17. [Excepción revisable](laboratorios/17-exception.md) — 3 pruebas.
18. [Deriva de configuración](laboratorios/18-config_diff.md) — 4 pruebas.
19. [Derechos efectivos esperados](laboratorios/19-permission_matrix.md) — 4 pruebas.
20. [Reconciliar activos](laboratorios/20-reconcile_assets.md) — 3 pruebas.
21. [Deriva de release](laboratorios/21-dependency_check.md) — 3 pruebas.
22. [SQLite capa app multitenant](laboratorios/22-tenant_contract.md) — 5 pruebas.
23. [Restore SQLite real](laboratorios/23-backup_contract.md) — 3 pruebas.
24. [CAS y rollback](laboratorios/24-closure_ledger.md) — 4 pruebas.
25. [Gate de críticos](laboratorios/25-audit_gate.md) — 4 pruebas.
26. [Informe integral](laboratorios/26-integrador.md) — 4 pruebas.

## Anexos
- [A — 52 invocaciones de demo/clase](anexos/A-python-ejecutados.md)
- [B — 100 pruebas individuales, suite y gate](anexos/B-regresion.md)
- [C — 76 consultas de referencia](anexos/C-catalogo.md)
- [D — 61 recetas](anexos/D-recetas.md)
- [E — 36 verificaciones pendientes](anexos/E-staging.md)
- [F — 8 talleres](anexos/F-talleres.md)
- [H — 28 CLI verificadas](anexos/H-cli-ejecutados.md)
- [J — Metodología y trazabilidad](anexos/J-metodologia.md)
- [K — Programa técnico de auditoría](anexos/K-guia-tecnica.md)
- [L — Programa SaaS/ERP](anexos/L-plan-saas.md)
- [M — Informe de ejemplo](anexos/M-informe-ejemplo.md)
- [18 plantillas CSV](plantillas/README.md), [evaluación y soluciones](evaluacion.md), [glosario](glosario.md), [registro de pruebas](registro-pruebas.md)
- [13 fuentes primarias/documentación R896–R908](referencia/fuentes.md).

## Reproducibilidad

~~~bash
python3 -B -m unittest discover -s tests -v
python3 -B codigo/demo.py zero_upper
python3 -B codigo/demo.py dashboard
python3 -B codigo/demo.py tenant_contract
python3 -B codigo/integrador.py
python3 -B codigo/gate.py
~~~

100 tests aprobados, 182 invocaciones (154 Python +28 CLI). El caso hipotético tiene seis criterios: 2 PASS, 2 FAIL, 1 PARTIAL, 1 UNKNOWN; cobertura concluyente 4/6=66,7%, aprobación aplicables 2/6=33,3%, concluyentes 2/4=50%. Estados de caso declarados ficcionalmente. Evidencia local real: SQLite restore 2 filas exactas, origen posteriormente 3, integrity ok; acceso capa app a/b positivo y cruzado/rol denegado; CAS rollback. No se validó IdP, RLS PostgreSQL, SQL Server, AV, SIEM, Docker ni servicios. Gate del caso HOLD (críticos A29-02/04/06 no PASS y falta owner), gate técnico 26/62 PASA_LOCAL, 36 NO_EJECUTADO, PENDIENTE. No certificación, no evaluación de activos de AutomatizaML. 

**Siguiente:** [Módulo 30 — Libro de gestión de riesgos, SGSI y continuidad](../30-riesgos-sgsi-continuidad/README.md).
