# Módulo 25 — SOC, EDR/XDR e inteligencia de amenazas

**Parte VII · Operaciones defensivas · Versión 0.25 · Disponible para revisión**

[Curso](../../README.md) · [Programa](../../docs/programa.md) · [Anterior: M24](../24-monitoreo-deteccion/README.md)

## Propósito

Convertir la telemetría estudiada en M24 en decisiones defendibles. Un SOC responsable no se mide por cuántas alertas genera: debe saber qué está observando, con qué calidad y oportunidad, qué desconoce, cómo investiga, cuándo escala y qué cambios puede autorizar. El módulo enlaza operaciones humanas, endpoint, correlación multifuente, threat hunting, CTI, ingeniería de detección y automatización supervisada.

**Prerequisitos:** 05–08 redes, 15 vulnerabilidades, 17–20 aplicaciones, 21–24 infraestructura y observabilidad. Python y SQL básicos; revisar M04 y M18. No es necesario disponer de licencias comerciales.

## Objetivos medibles

- Diseñar un SOC proporcional al riesgo con RACI, capacidad, SLA, escalamiento y cobertura.
- Distinguir evento, alerta, caso e incidente; modelar estados y priorizar sin confundir score con certeza.
- Explicar arquitectura EPP/EDR/XDR, salud del sensor, identidad de proceso, fuentes y límites de visibilidad.
- Reconstruir hipótesis con correlación, búsqueda parametrizada, timestamps, controles por tenant y contraejemplos.
- Gestionar CTI e indicadores por procedencia, vigencia, tipo y restricciones de difusión; comprender STIX/TAXII y modelos de enriquecimiento.
- Vincular KEV, EPSS, CVSS, exposición e impacto sin convertir puntuaciones en verdad operacional.
- Evaluar detecciones y propuestas SOAR con autorización, idempotencia, CAS, dependencias, privacidad y rollback.
- Elaborar caso aplicado a servicios SaaS documentales, RAG y ERP con evidencia verificable y criterios de incorporación gradual.

## Ruta pedagógica

1. Lecciones 01–09: organización y flujo del SOC.
2. Lecciones 10–17: endpoint y XDR, instrumentación y calidad de fuentes.
3. Lecciones 18–22: investigación, hunting y evidencia.
4. Lecciones 23–33: CTI, indicadores, intercambio y vulnerabilidades.
5. Lecciones 34–40: detección, evaluación, respuesta aprobada y privacidad.
6. Lecciones 41–46: arquitectura, casos sectoriales y proyecto integrador.

## Lecciones (46)

1. [SOC: operación defensiva, propósito, límites y resultados medibles](01-soc.md)
2. [Diseño SOC interno, compartido, MSSP/MDR y operación gradual](02-modelos.md)
3. [Roles SOC, RACI, escalamiento y turnos](03-roles.md)
4. [Del evento al expediente: workflow, hipótesis y cierre](04-workflow.md)
5. [Triage: impacto, confianza, severidad, criticidad y orden de atención](05-priorizacion.md)
6. [Colas de trabajo, asignación, idempotencia y concurrencia](06-cola.md)
7. [SLA de atención, SLO de detección, MTTD, MTTA, MTTR y sesgos](07-metricas.md)
8. [Capacidad defensiva: backlog, guardias, costes y límites de atención](08-capacidad.md)
9. [Matriz de capacidades, ATT&CK, D3FEND y prueba de cobertura](09-cobertura.md)
10. [Endpoint, antivirus, EPP, EDR y telemetría: fronteras de capacidad](10-endpoint.md)
11. [Agentes EDR: arquitectura, enrolamiento, salud y gestión de políticas](11-sensor.md)
12. [Árbol de procesos: identidad, parent-child, PID reuse y causalidad](12-procesos.md)
13. [Normalización endpoint Windows/Linux y sensibilidad de campos](13-fuentes.md)
14. [Identidad de archivo, hashes, firmas, reputación y provenance](14-archivo.md)
15. [Inventario y baseline de endpoints, aplicaciones y versiones](15-inventario.md)
16. [osquery, Sysmon, Wazuh y herramientas de recolección: selección](16-herramientas.md)
17. [De EDR a XDR: integración de identidad, correo, endpoint, cloud y aplicaciones](17-xdr.md)
18. [Threat hunting: hipótesis, población, fuente y búsqueda reproducible](18-hunting.md)
19. [KQL y consultas de investigación XDR: esquemas, joins y coste](19-kql.md)
20. [Deduplicación y agrupación de alertas, no de incidentes](20-agrupacion.md)
21. [Investigación: hipótesis alternativas y calidad epistemológica](21-investigacion.md)
22. [Evidencia de endpoint, integridad, minimización y cadena de custodia](22-evidencia.md)
23. [Inteligencia de amenazas: necesidades, ciclo, niveles y feedback](23-cti.md)
24. [IOC, observables, IOA, TTP: tipos, semántica y caducidad](24-indicadores.md)
25. [Calidad CTI, fuentes, confianza, corroboración y sesgos](25-confianza.md)
26. [FIRST TLP 2.0, compartición, necesidad de saber y datos sensibles](26-tlp.md)
27. [STIX 2.1: SDO, SCO, SRO, Bundle, pattern y tiempo](27-stix.md)
28. [TAXII 2.1: API roots, collections, paginación y checkpoint](28-taxii.md)
29. [Versionado CTI, revocación, lifecycle y deduplicación durable](29-almacenamiento.md)
30. [MISP y OpenCTI: flujos de análisis, relaciones, warninglists y conectores](30-misp.md)
31. [CISA KEV, inventario de vulnerabilidades y priorización basada en afectación](31-kev.md)
32. [CVSS v4, EPSS, riesgo contextual y decisiones sin confundir métricas](32-epss.md)
33. [Retrospective hunting, indicadores tardíos y ventanas de observación](33-retrohunt.md)
34. [Detección como código: reglas, revisión, pruebas y publicación](34-deteccion-codigo.md)
35. [Evaluación de detecciones: precisión, recall, episodios y falsos negativos](35-evaluacion.md)
36. [Respuesta EDR: aislamiento, cuarentena y límites de seguridad](36-decisiones.md)
37. [SOAR: orquestación segura, dry-run, aprobación y límites de automatización](37-soar.md)
38. [Control de ejecución, estados, versiones, CAS y auditoría de propuestas](38-ledger.md)
39. [Impacto de propuestas de contención, dependencias y continuidad operacional](39-dependencias.md)
40. [Seguridad y privacidad del SOC: acceso, segregación de tenants, secretos](40-privacidad.md)
41. [Caso Firmatraza: SOC de firma, autorización y evidencias documentales](41-firmatraza.md)
42. [Caso Deepquery: SOC de RAG, herramientas de agentes y seguridad IA](42-deepquery.md)
43. [Caso Odoo, nómina y Softland: endpoints, cambios administrativos y continuidad](43-odoo.md)
44. [Arquitectura gradual SOC de bajo costo: VPS, flota y plataforma gestionada](44-arquitectura.md)
45. [Ejercicio tabletop, pruebas de respuesta y mejora continua](45-tabletop.md)
46. [Expediente final SOC: matriz, reglas, inteligencia y gate](46-integrador.md)

## Laboratorios (32)

Cada práctica contiene objetivos, mecanismo, ejecución, interpretación de resultados, pruebas positivas y negativas, variaciones y límites. Ejecutar exclusivamente con los datos de aula; no instalar agentes ni operar un endpoint real para completarlas.

1. [backlog](laboratorios/01-backlog.md)
2. [casos](laboratorios/02-casos.md)
3. [prioridad](laboratorios/03-prioridad.md)
4. [cola](laboratorios/04-cola.md)
5. [sla](laboratorios/05-sla.md)
6. [cobertura](laboratorios/06-cobertura.md)
7. [sensor](laboratorios/07-sensor.md)
8. [procesos](laboratorios/08-procesos.md)
9. [normalizar](laboratorios/09-normalizar.md)
10. [hashes](laboratorios/10-hashes.md)
11. [baseline](laboratorios/11-baseline.md)
12. [correlacion](laboratorios/12-correlacion.md)
13. [hunting](laboratorios/13-hunting.md)
14. [agrupacion](laboratorios/14-agrupacion.md)
15. [hipotesis](laboratorios/15-hipotesis.md)
16. [evidencia](laboratorios/16-evidencia.md)
17. [cti](laboratorios/17-cti.md)
18. [indicadores](laboratorios/18-indicadores.md)
19. [tlp](laboratorios/19-tlp.md)
20. [stix](laboratorios/20-stix.md)
21. [taxii](laboratorios/21-taxii.md)
22. [intelstore](laboratorios/22-intelstore.md)
23. [vuln](laboratorios/23-vuln.md)
24. [tiempo](laboratorios/24-tiempo.md)
25. [fixture_replay](laboratorios/25-fixture_replay.md)
26. [medicion](laboratorios/26-medicion.md)
27. [decision](laboratorios/27-decision.md)
28. [soar](laboratorios/28-soar.md)
29. [acciones](laboratorios/29-acciones.md)
30. [segmentacion](laboratorios/30-segmentacion.md)
31. [privacidad](laboratorios/31-privacidad.md)
32. [gate](laboratorios/32-gate.md)

## Anexos y materiales

- [A — 65 comandos Python ejecutados](anexos/A-comandos-ejecutados.md).
- [B — 173 invocaciones individuales de regresión](anexos/B-regresion.md).
- [C — catálogo de 102 consultas/comandos de referencia](anexos/C-catalogo.md).
- [D — 70 recetas de diagnóstico](anexos/D-recetas.md).
- [E — 33 verificaciones de staging pendientes](anexos/E-staging.md).
- [F — 8 talleres integradores](anexos/F-talleres.md).
- [G — adopción gradual para un SOC pequeño](anexos/G-adopcion-soc.md).
- [H — 51 comandos adicionales de fixtures ejecutados](anexos/H-comandos-fixtures.md).
- [I — investigación y CTI razonadas](anexos/I-hunting-cti.md).
- [Reglas y configuraciones de referencia](referencia/README.md).
- [18 plantillas CSV](plantillas/README.md), [glosario](glosario.md), [evaluación y soluciones](evaluacion.md), [registro de pruebas](registro-pruebas.md).
- [41 fuentes adicionales, R756–R796](../../docs/referencias.md), entre ellas NIST, MITRE, FIRST, CISA, OASIS y documentación de plataformas.

## Reproducibilidad y evidencia

~~~bash
python3 -B -m unittest discover -s tests -p test_soc25.py -v
python3 -B codigo/gate.py
~~~

32 programas Python, 173 pruebas unitarias aprobadas y 289 invocaciones registradas en aula (238 Python y 51 adicionales). Gate 31/64 PASA_LOCAL, 33 NO_EJECUTADO: PENDIENTE. No se utilizaron endpoints ni cuentas reales. Las prácticas locales no certifican capacidades EDR/XDR, motores de detección o conformidad STIX/TAXII. Las configuraciones de referencia son material de aprendizaje, no despliegues. Consultar [normas](../../docs/seguridad-laboratorios.md) y [registro detallado](registro-pruebas.md).

**Siguiente unidad:** [módulo 26 — SIEM, IDS/IPS, Wazuh y Suricata](../26-siem-ids-ips/README.md).
