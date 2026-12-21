# Módulo 15 — Vulnerabilidades, CVE/CWE, CVSS y EPSS

[Volver al curso](../../README.md) · [Módulo 14](../14-inventario-exposicion/README.md)

**Propósito.** Comprender los mecanismos internos de las vulnerabilidades, interpretar sus fuentes y medir severidad y señales sin confundirlas con riesgo local. Construir una cartera de remediación sustentada por identidad de artefacto, evidencia y contexto (Linux, VPS, Docker y SaaS multitenant).

**Competencias medibles:** formalizar invariantes de límites y autorización; clasificar debilidad vs vulnerabilidad; reconciliar registros y comparadores por ecosistema; demostrar aplicabilidad con fuentes y condición; interpretar VEX y SBOM; calcular CVSS 3.1 base, temporal y ambiental con trazas; validar vector y MacroVector 4.0; calcular su puntuación con tablas fijadas y verificar compatibilidad con FIRST; calcular métricas probabilísticas de un fixture; manejar vigencia EPSS/KEV, triage, prioridad, cambio y retest.

**Prerrequisitos:** 03, 04, 05–08, 13–14. **Dedicación orientativa:** 32–46 horas (estimación no pilotada). **Entorno:** Python 3.12 estándar; Node.js opcional para contraste S, tablas externas para R/S; Bash, dpkg opcional solo para comparación de seis pares ficticios.

## Alcance y seguridad

No se ejecuta escaneo, explotación, conexión externa, descarga de feeds, instalación de paquetes, descubrimiento de sistemas, cambios de infraestructura ni consultas de inventario del host. Solo datos ficticios LAB, modelos de control, comparaciones y aritmética. Los avisos LAB no corresponden a CVE reales. Las conclusiones del aula no representan sistemas reales, certificaciones, obligaciones jurídicas ni autorizaciones de cambio. La extensión de scoring requiere datos públicos de referencia obtenidos manualmente antes de la práctica; S ejecuta opcionalmente un algoritmo local de referencia revisado y fijado, en entorno de aula aislado sin red. Las referencias oficiales explican mecanismos, no se reproduce explotación.

## Teoría — 22 lecciones

- [15.01 — La vulnerabilidad como propiedad verificable de un sistema](01-fundamentos.md)
- [15.02 — Anatomía de errores de memoria, tipos y límites](02-memoria.md)
- [15.03 — Anatomía de vulnerabilidades de lógica y aplicaciones multitenant](03-autorizacion.md)
- [15.04 — CVE, CNA, registros, evolución y procedencia](04-cve.md)
- [15.05 — CWE: de síntoma a causa raíz](05-cwe.md)
- [15.06 — Versiones, comparadores y conjuntos afectados](06-versiones.md)
- [15.07 — Linux: parches de seguridad, backport y runtime](07-distribuciones.md)
- [15.08 — Dependencias, SBOM y artefactos efectivos](08-sbom.md)
- [15.09 — Aplicabilidad: de coincidencia de versión a condición sustentada](09-aplicabilidad.md)
- [15.10 — VEX: estados afectados, corregidos, desconocidos y justificación](10-vex.md)
- [15.11 — CVSS 3.1: cálculo base desde las métricas hasta el número](11-cvss31-base.md)
- [15.12 — CVSS 3.1 temporal y ambiental: contexto, no riesgo total](12-cvss31-contexto.md)
- [15.13 — CVSS 4.0: estructura, MacroVectors e interpolación](13-cvss40.md)
- [15.14 — EPSS: probabilidad, percentil, calibración y evaluación](14-epss.md)
- [15.15 — KEV, SSVC, señales y tiempo de evidencia](15-otros-indicadores.md)
- [15.16 — Triage, duplicados, conflictos y falsos positivos](16-triage.md)
- [15.17 — Política de priorización de correcciones por contexto](17-prioridad.md)
- [15.18 — Ingeniería del parche: cambio, continuidad y retest](18-remediacion.md)
- [15.19 — Gobierno de cartera: métricas, cobertura y SLA](19-metricas.md)
- [15.20 — Caso integrador: cartera de vulnerabilidades de un SaaS ficticio](20-integracion.md)

- [15.21 — CVSS 4.0: algoritmo de puntuación, paso a paso](21-cvss40-puntuacion.md)
- [15.22 — Ingeniería de verificación de cálculos de seguridad](22-cvss40-verificacion.md)

## Práctica — 19 laboratorios

Cada laboratorio incorpora una explicación del código, salida comprobada, experimento guiado, pruebas negativas/regresión, oráculo y límites de inferencia.

- [Laboratorio A — Validación de límites de una trama](laboratorios/A-limites.md)
- [Laboratorio B — Matriz de autorización multitenant](laboratorios/B-autorizacion.md)
- [Laboratorio C — Ciclo de vida y reconciliación de avisos](laboratorios/C-registros.md)
- [Laboratorio D — Comparación de versiones y rangos](laboratorios/D-versiones.md)
- [Laboratorio E — Comparador nativo de revisiones Debian](laboratorios/E-debian.md)
- [Laboratorio F — Conciliar build y metadatos de ejecución](laboratorios/F-sbom.md)
- [Laboratorio G — Interpretación conservadora de avisos](laboratorios/G-aplicabilidad.md)
- [Laboratorio H — Vigencia y ámbito de VEX simbólico](laboratorios/H-vex.md)
- [Laboratorio I — CVSS 3.1: cálculo base, temporal y ambiental](laboratorios/I-cvss31.md)
- [Laboratorio J — CVSS 4.0: parser y clases de equivalencia](laboratorios/J-cvss40.md)
- [Laboratorio K — Probabilidades y calibración sintéticas](laboratorios/K-epss.md)
- [Laboratorio L — Fuentes KEV y EPSS con fecha de corte](laboratorios/L-senales.md)
- [Laboratorio M — Agrupar observaciones sin borrar conflicto](laboratorios/M-triage.md)
- [Laboratorio N — Política transparente de atención](laboratorios/N-prioridad.md)
- [Laboratorio O — Cambio y retest documentados](laboratorios/O-remediacion.md)
- [Laboratorio P — Cartera y cumplimiento con denominador fijo](laboratorios/P-metricas.md)
- [Laboratorio Q — Cartera de cuatro avisos ficticios](laboratorios/Q-integrador.md)

- [Laboratorio R — Puntuación CVSS 4.0 con traza](laboratorios/R-puntuacion.md)
- [Laboratorio S — Contraste con referencia FIRST](laboratorios/S-contraste.md)

## Catálogos y recetas

- [A — Validación, identidad y aplicabilidad](anexos/A-identidad-version.md)
- [B — CVSS: cálculos y trazas](anexos/B-cvss.md)
- [C — Señales, estadística, priorización y cartera](anexos/C-ep-gestion.md)
- [D — Catálogo de comandos reproducibles](anexos/D-comandos.md)
- [E — Referencia de plataforma y herramientas (no ejecutadas)](anexos/E-referencias-plataformas.md)
- [F — Recetas de diagnóstico y gestión](anexos/F-recetas.md)

- [G — CVSS 4.0: 12 comandos y 23 oráculos de regresión](anexos/G-cvss40-puntuacion.md)

246 expresiones evaluadas + 108 comandos ejecutados + 20 referencias o consultas de plataforma no ejecutadas; 33 recetas de la primera edición, más 6 recetas y 12 entradas de comandos en G (algunas repetidas). [Preparación de expresiones](anexos/preparacion.py).

## Plantillas de gestión

- [01-caso.csv](plantillas/01-caso.csv)
- [02-sbom.csv](plantillas/02-sbom.csv)
- [03-cvss.csv](plantillas/03-cvss.csv)
- [04-senales.csv](plantillas/04-senales.csv)
- [Revisión de afirmación VEX — aula](plantillas/05-vex.md)
- [Plan de cambio y retest — aula](plantillas/06-remediacion.md)
- [07-cartera.csv](plantillas/07-cartera.csv)
- [Excepción temporal — aula](plantillas/08-excepcion.md)

Ocho plantillas de aula; no publicar información real. Completar con ámbito, fechas, evidencia y responsable.

## Evaluación

[Evaluación (100 puntos)](evaluacion.md) · [Soluciones y rúbrica](soluciones.md) · [Glosario](glosario.md) · [Registro de pruebas](registro-pruebas.md) · [Referencias R226–R254](../../docs/referencias.md).

**Verificación.** 171 pruebas unitarias sin saltos, 20 scripts y 19 laboratorios. Los tres nuevos scripts requieren datos externos fijados; S requiere además Node. Un test recorrió las 2.592 combinaciones base CVSS 3.1 verificando rango/granularidad; dos puntuaciones base se contrastaron con ejemplos numéricos de FIRST. El código 3.1 incluye fórmulas base, temporal y ambiental, no validación completa independiente. El parser 4.0 valida vector y clasifica MacroVector sin calcular score. La extensión implementa scoring con las tablas externas; 23 regresiones y 116.998 comparaciones contra FIRST (104.976 base exhaustivas, 12.000 contextuales y 22 diseñadas) coinciden en clase y score de compatibilidad. La aritmética Decimal difiere en 561 fronteras; no es validación exhaustiva ambiental. El EPSS es un conjunto de probabilidades y etiquetas sintéticas para evaluación estadística, no entrenamiento ni consulta del modelo real.

```bash
python3 -B -m unittest discover -s tests -v
python3 -B codigo/cvss31.py
python3 -B codigo/cvss40.py
python3 -B codigo/integrador.py
```

**Siguiente unidad:** [módulo 16 — Validación controlada de vulnerabilidades y remediación](../16-validacion-remediacion/README.md).
