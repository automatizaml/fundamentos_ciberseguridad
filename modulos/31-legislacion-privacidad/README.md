# Módulo 31 · Legislación chilena, privacidad y cumplimiento normativo

Libro especializado de ciberseguridad aplicada. **Corte normativo 26-12-2026.** La Ley 21.855 desplaza la entrada general de la reforma de la Ley 21.719 al 15-10-2027; no confundir con obligaciones actuales. [Fuentes oficiales y fecha](referencia/fuentes.md).

**45 capítulos · 12.432 palabras de teoría (recuento aproximado por espacios) · 34 laboratorios · 158 pruebas aprobadas · 22 plantillas · 10 talleres.**

## Objetivos medibles

Al finalizar, podrás:

- Construir y justificar una matriz de aplicabilidad por periodo, actividad, obligación, control y evidencia.
- Modelar tratamientos, roles, finalidades, derechos, retención, terceros y EIPD sin confundir requisitos actuales y futuros.
- Evaluar rutas y relojes de reporte en incidentes hipotéticos, con incertidumbre explícita.
- Diseñar expedientes de firma y documentación laboral verificables, distinguiendo FES, FEA y formalidades.
- Probar controles de privacidad, RAG y restauración; documentar pendientes sin afirmar cumplimiento.

## Cómo estudiar

Primero leer el bloque jurídico, luego traducir cada norma a requisitos y pruebas, finalmente desarrollar talleres. Los ejemplos son hipotéticos; ningún dato real. Lectura estimada orientativa 10–14 h, prácticas y proyecto 15–25 h según experiencia. Python 3.10+, biblioteca estándar y zona America/Santiago disponible; no requiere servidores ni credenciales. Asesoría jurídica y revisión de fuentes indispensables para aplicar a casos reales.

## Índice

### I · Fundamentos, vigencia y obligaciones actuales/futuras

- [01 · De la seguridad técnica al cumplimiento: qué se protege y por qué](01-derecho-y-tecnologia.md)
- [02 · Calendario normativo chileno: publicación, vigencia y versiones](02-calendario-juridico.md)
- [03 · Matriz de aplicabilidad: no todas las leyes operan sobre todas las empresas igual](03-aplicabilidad-y-matriz.md)
- [04 · Ley 19.628 vigente al corte: obligaciones que ya existen](04-ley19628-actual.md)
- [05 · Datos personales, sensibles, seudónimos y metadatos](05-clasificacion-identificabilidad.md)
- [06 · Responsable, mandatario o encargado: el mapa de roles por actividad](06-responsable-encargado.md)
- [07 · Bases de licitud: no pedir consentimiento para todo ni inventar excepciones](07-bases-licitud.md)
- [08 · Consentimiento verificable y separación entre actos distintos](08-consentimiento.md)
- [09 · Finalidad, minimización, calidad y transparencia](09-finalidad-transparencia.md)
- [10 · Derechos de las personas: régimen vigente y reforma de 2027](10-derechos-y-vigencia.md)
- [11 · Construir un workflow de atención de derechos y exportación protegida](11-workflow-derechos.md)
- [12 · Retención, supresión, anonimización y copias de seguridad](12-retencion-y-supresion.md)

### II · Arquitectura de privacidad y terceros

- [13 · Datos sensibles, biometría, menores y trabajadores](13-datos-sensibles-y-especiales.md)
- [14 · Evaluación de impacto en protección de datos (EIPD/DPIA)](14-evaluacion-impacto.md)
- [15 · Privacidad desde el diseño y por defecto](15-privacidad-por-diseno.md)
- [16 · Aislamiento multitenant y autorización documental](16-aislamiento-y-acceso.md)
- [17 · Confidencialidad, cifrado y administración de llaves](17-cifrado-y-secretos.md)
- [18 · Logs, observabilidad y privacidad](18-logs-y-observabilidad.md)
- [19 · Seudonimización, agregación y anonimización](19-analitica-y-anonimizacion.md)
- [20 · Proveedores, encargados y cadena de subprocesamiento](20-proveedores-y-contratos.md)
- [21 · Transferencias internacionales y residencia de datos](21-transferencias-internacionales.md)

### III · Brechas, Ley Marco de Ciberseguridad y respuesta

- [22 · Incidentes de seguridad de datos personales](22-brechas-privacidad.md)
- [23 · Procedimiento de decisión y comunicación de incidentes](23-flujo-incidentes.md)
- [24 · Ley 21.663: aplicabilidad y servicios esenciales](24-ley-marco-aplicabilidad.md)
- [25 · Obligaciones generales y obligaciones reforzadas de OIV](25-deberes-anci-oiv.md)
- [26 · ¿Cuándo es significativo un incidente?](26-incidente-significativo.md)
- [27 · Plazos de reporte a CSIRT Nacional](27-plazos-reporte-anci.md)
- [28 · Una brecha, varias rutas: ANCI, privacidad, cliente](28-doble-ruta-reporte.md)

### IV · Responsabilidad, delitos y evidencia

- [29 · Fiscalización, sanciones y modelos de prevención](29-fiscalizacion-sanciones.md)
- [30 · Ley 21.459 y distinciones penales fundamentales](30-delitos-informaticos.md)
- [31 · Auditoría, pruebas de seguridad y autorización](31-evaluacion-autorizada.md)
- [32 · Evidencia digital, integridad, custodia y límites probatorios](32-evidencia-digital.md)

### V · Firma electrónica y documentación laboral

- [33 · Ley 19.799: firma electrónica simple y avanzada](33-firma-electronica-ley19799.md)
- [34 · Diseño de expediente probatorio de una FES](34-evidencia-fes.md)
- [35 · OTP, enlaces mágicos y experiencia de firma móvil](35-otp-magic-links.md)
- [36 · Firma masiva: 100 documentos en una operación](36-firma-masiva.md)
- [37 · Documentación laboral electrónica: condiciones de la DT](37-documentacion-laboral.md)
- [38 · Acceso a fiscalización e inalterabilidad](38-fiscalizacion-dt.md)
- [39 · Dossier de Firmatraza para revisión laboral](39-dossier-dt.md)

### VI · RRHH, marketing, IA y preparación

- [40 · RRHH, nómina y People Analytics](40-privacidad-en-rrhh.md)
- [41 · Marketing, correos comerciales y listas de supresión](41-marketing-y-prospeccion.md)
- [42 · Deepquery: privacidad y RAG desde la ingesta a la respuesta](42-rag-y-agentes.md)
- [43 · Normas sectoriales y comparación internacional](43-sector-y-gdpr.md)
- [44 · Plan de implementación antes de la reforma](44-hoja-de-ruta.md)
- [45 · Proyecto final: expediente de privacidad y cumplimiento de un SaaS chileno](45-proyecto-aplicado.md)

## Laboratorios

Desde carpeta del módulo:

```bash
python3 codigo/demo.py L01-calendario
python3 -m unittest discover -s tests -v
python3 codigo/demo.py all
```

Cada laboratorio incluye mecanismo, resultado esperado y modificación guiada. Ver [registro de pruebas](registro-pruebas.md).
- [L01-calendario](laboratorios/L01-calendario.md)
- [L02-aplicabilidad](laboratorios/L02-aplicabilidad.md)
- [L03-clasificacion](laboratorios/L03-clasificacion.md)
- [L04-roles](laboratorios/L04-roles.md)
- [L05-licitud](laboratorios/L05-licitud.md)
- [L06-consentimiento](laboratorios/L06-consentimiento.md)
- [L07-minimizacion](laboratorios/L07-minimizacion.md)
- [L08-derechos-plazos](laboratorios/L08-derechos-plazos.md)
- [L09-exportacion](laboratorios/L09-exportacion.md)
- [L10-workflow](laboratorios/L10-workflow.md)
- [L11-retencion](laboratorios/L11-retencion.md)
- [L12-restore-privacidad](laboratorios/L12-restore-privacidad.md)
- [L13-impacto](laboratorios/L13-impacto.md)
- [L14-privacidad-defecto](laboratorios/L14-privacidad-defecto.md)
- [L15-acceso](laboratorios/L15-acceso.md)
- [L16-seudonimos](laboratorios/L16-seudonimos.md)
- [L17-logs](laboratorios/L17-logs.md)
- [L18-agregacion](laboratorios/L18-agregacion.md)
- [L19-contrato](laboratorios/L19-contrato.md)
- [L20-transferencia](laboratorios/L20-transferencia.md)
- [L21-brecha](laboratorios/L21-brecha.md)
- [L22-anci-alcance](laboratorios/L22-anci-alcance.md)
- [L23-significancia](laboratorios/L23-significancia.md)
- [L24-relojes](laboratorios/L24-relojes.md)
- [L25-rutas](laboratorios/L25-rutas.md)
- [L26-alcance](laboratorios/L26-alcance.md)
- [L27-custodia](laboratorios/L27-custodia.md)
- [L28-documento](laboratorios/L28-documento.md)
- [L29-desafio](laboratorios/L29-desafio.md)
- [L30-lote](laboratorios/L30-lote.md)
- [L31-dt](laboratorios/L31-dt.md)
- [L32-supresion](laboratorios/L32-supresion.md)
- [L33-rag](laboratorios/L33-rag.md)
- [L34-gate](laboratorios/L34-gate.md)

## Anexos y guías

- [Comandos ejecutados](anexos/A-python-ejecutados.md) y [regresión](anexos/B-regresion.md)
- [Catálogo de 66 consultas/operaciones de referencia](anexos/C-catalogo-referencia.md) y [40 recetas de diagnóstico](anexos/D-recetas.md)
- [38 verificaciones de staging pendientes](anexos/E-staging.md) y [10 talleres](anexos/F-talleres.md)
- [Firma y gestor documental](anexos/J-firmatraza.md), [RAG empresarial](anexos/K-deepquery.md), [Nómina/ERP y BI](anexos/L-nomina.md)
- [22 plantillas editables](plantillas/README.md), [glosario](glosario.md), [fuentes oficiales](referencia/fuentes.md)
- [Evaluación](evaluacion.md) y [soluciones](soluciones.md)

## Estado y límites

Redactado, pendiente de aprobación del autor. Las prácticas son locales, no hay auditoría, certificación, firma real, evaluación de entidades concretas, reportes enviados ni datos personales. Las 38 verificaciones de staging siguen abiertas. Aplicar legislación y doctrina con asesoría especializada y fuentes vigentes; el módulo no reemplaza decisión de autoridad o abogado.

Anterior: [Módulo 30](../30-riesgos-sgsi-continuidad/README.md). Siguiente: [Módulo 32 — Proyecto integrador](../32-proyecto-integrador/README.md).
