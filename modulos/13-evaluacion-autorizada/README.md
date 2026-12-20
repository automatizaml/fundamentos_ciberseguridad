# Módulo 13 — Metodologías de evaluación de seguridad autorizada

[Curso](../../README.md) · [Programa](../../docs/programa.md) · [Módulo anterior](../12-firmas-pqc/README.md)

**Parte IV: Evaluación autorizada · Nivel técnico avanzado · 60–80 horas orientativas (no pilotadas).**

Este módulo inicia la parte de evaluación autorizada. Desarrolla la metodología profesional de principio a fin: autorización, planificación, criterios, muestreo, verificación, evidencia, incertidumbre, priorización, informe y retest. El objetivo no es coleccionar alertas ni ejecutar técnicas de intrusión; es hacer afirmaciones reproducibles y limitadas por la evidencia.

## Competencias medibles

- Especificar alcance exacto, autoridad, métodos, ventana, exclusiones, límites, parada y recuperación; rechazar solicitudes fuera de alcance y cambios obsoletos.
- Mapear activos y flujos de datos sintéticos a controles, requisitos y pruebas; distinguir examen, entrevista y prueba, y criterios NIST/OWASP.
- Aplicar muestreo hipergeométrico, diseño de casos positivos/negativos, métricas de cobertura y oráculos con precondiciones y efectos.
- Reproducir prueba HTTP de contrato sobre servidor efímero propio y aislamiento de filas SQLite en memoria; comprobar regresión.
- Preservar evidencia mínima verificable, distinguir hash de autenticidad, agrupar señales y calcular errores sobre verdad sintética.
- Diferenciar CVSS, EPSS, KEV, contexto y prioridad local; redactar hallazgos, plan de remediación, informe y retest independiente.

## 18 lecciones (15.766 palabras de teoría)

- [01. Evaluar seguridad: demostrar propiedades, no acumular alertas](01-evaluacion.md)
- [02. Autorización, alcance jurídico y protección de datos](02-autorizacion.md)
- [03. Reglas de compromiso (RoE), exclusiones y gestión de cambios](03-reglas-compromiso.md)
- [04. Metodologías y ciclo de evaluación: NIST, OWASP y trazabilidad](04-metodologias.md)
- [05. Del riesgo al objeto de prueba: activos, flujos y fronteras](05-activos-flujos.md)
- [06. Diseño de un plan de pruebas: controles, oráculos y cobertura](06-diseno-pruebas.md)
- [07. Muestreo, diseño estadístico y límites de inferencia](07-muestreo.md)
- [08. Oráculos, controles negativos y pruebas de efectos laterales](08-oraculos.md)
- [09. Preflight, presupuesto de ejecución y criterios de parada](09-preflight.md)
- [10. Evidencia técnica, cadena de custodia y minimización](10-evidencia.md)
- [11. Examen de configuración, entrevistas y triangulación](11-examen.md)
- [12. Señales, falsos positivos, falsos negativos y deduplicación](12-triage.md)
- [13. Comprobación efectiva de un servicio HTTP propio](13-http.md)
- [14. Verificación de aislamiento y efectos en base de datos](14-sqlite.md)
- [15. Priorizar hallazgos: severidad técnica, amenaza y contexto](15-priorizacion.md)
- [16. Hallazgos, causa raíz, remediación y aceptación de riesgos](16-hallazgos.md)
- [17. Informes técnicos, comunicación ejecutiva y métricas](17-informes-metricas.md)
- [18. Caso integrador: evaluación de un portal documental y retest](18-integracion.md)

## 17 laboratorios de código original

- [Laboratorio A — Motor de alcance con denegación por defecto](laboratorios/A-alcance.md)
- [Laboratorio B — Cambios de alcance con revisión esperada](laboratorios/B-cambios.md)
- [Laboratorio C — Mapa de flujos y requerimientos de control](laboratorios/C-amenazas.md)
- [Laboratorio D — Matriz de cobertura, estados y builds](laboratorios/D-matriz.md)
- [Laboratorio E — Muestreo hipergeométrico exacto](laboratorios/E-muestreo.md)
- [Laboratorio F — Oráculo con efecto lateral y error de entorno](laboratorios/F-oraculos.md)
- [Laboratorio G — Cuotas y parada enclavada](laboratorios/G-presupuesto.md)
- [Laboratorio H — Manifiesto, conjunto exacto y bytes](laboratorios/H-evidencia.md)
- [Laboratorio I — Examen tipado de configuración declarada/efectiva](laboratorios/I-configuracion.md)
- [Laboratorio J — Triage, tasa base y deduplicación](laboratorios/J-triage.md)
- [Laboratorio K — Prueba de contrato HTTP propio y retest](laboratorios/K-http.md)
- [Laboratorio L — SQLite: control de pertenencia y efectos](laboratorios/L-bd.md)
- [Laboratorio M — Prioridad contextual, amenaza y vigencia](laboratorios/M-prioridad.md)
- [Laboratorio N — Ciclo de hallazgo y retest independiente](laboratorios/N-flujo.md)
- [Laboratorio O — Corte temporal y métricas de cartera](laboratorios/O-metricas.md)
- [Laboratorio P — Exportación reproducible de hallazgos](laboratorios/P-reporte.md)
- [Laboratorio Q — Evaluación completa de configuración y retest](laboratorios/Q-integrador.md)

## Requisitos y ejecución

Linux x86_64 y Python 3.12.16 de referencia (biblioteca estándar; SQLite enlazado 3.55.0). No requiere pip, paquetes externos, credenciales, acceso privilegiado ni servidores externos. Desde la carpeta del módulo en una VM propia aislada:

```bash
python3 --version
python3 -B -m unittest discover -s tests -v
python3 -B codigo/integrador.py
```

Las prácticas son offline salvo K, que crea servidor HTTP propio en 127.0.0.1 y puerto efímero. Tres solicitudes secuenciales fijas por perfil, timeouts y cierre. No recibe destinos por argumento, no usa TLS ni autenticación real. SQLite L usa solo base en memoria y datos sintéticos. No se cambia configuración de SO, no se escanea, captura, prueba carga, envían correos, ni se consulta ningún servicio de terceros. Los programas de alcance y aprobación son modelos simbólicos; sus decisiones no autorizan legalmente acciones. Windows/macOS no probados. No utilizar sistemas reales, convertir scripts en herramientas genéricas ni reutilizar fixtures como controles de producción.

## Anexos: 284 expresiones y comandos, 26 recetas

- [A — Alcance, plan, oráculos y guardia](anexos/A-alcance-casos.md) (58 expresiones).
- [B — Muestreo, triage y métricas](anexos/B-estadistica-metricas.md) (57 expresiones).
- [C — Evidencia, configuración, prioridad y retest](anexos/C-evidencia-retest.md) (62 expresiones).
- [D — Comandos Python, unittest y POSIX](anexos/D-comandos.md) (107 comandos ejecutados).
- [E — Recetas de diagnóstico](anexos/E-recetas.md) (26 recetas).

## Plantillas reutilizables (8)

- [01 — Reglas de compromiso](plantillas/01-roe.md).
- [02 — Matriz de casos CSV](plantillas/02-matriz.csv).
- [03 — Ficha de caso y oráculo](plantillas/03-caso.md).
- [04 — Registro de evidencia y custodia](plantillas/04-evidencia.md).
- [05 — Hallazgo individual](plantillas/05-hallazgo.md).
- [06 — Corrección, retest y regresión](plantillas/06-retest.md).
- [07 — Informe técnico y ejecutivo](plantillas/07-informe.md).
- [08 — Cambio de alcance](plantillas/08-cambio.md).

Las plantillas son propuestas didácticas originales, no autorizaciones ni contratos reales. Completar solo con datos sintéticos si se comparten públicamente.

## Evaluación y verificación

[Evaluación (100 puntos)](evaluacion.md) · [Soluciones y rúbrica](soluciones.md) · [Glosario](glosario.md) · [Registro de pruebas](registro-pruebas.md) · [Referencias R192–R205](../../docs/referencias.md).

129 pruebas aprobadas sin saltos; 17 scripts originales y bloques guiados ejecutados, más un archivo de preparación de catálogos. 177 expresiones y 107 comandos verificados. Los resultados corresponden a fixtures e instrumentos de aula, no a un servicio real; no certifican conformidad ASVS, NIST ni jurídica, no calculan CVSS ni obtienen datos CVE/EPSS/KEV en vivo. La estimación temporal no fue pilotada.

**Siguiente unidad:** [módulo 14 — Inventario y exposición de activos autorizados](../14-inventario-exposicion/README.md).
