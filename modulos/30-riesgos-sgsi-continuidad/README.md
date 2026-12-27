# Módulo 30 — Gestión de riesgos de ciberseguridad, SGSI y continuidad del negocio

**Libro dentro del curso · Parte VIII · Edición 0.30 · 26-12-2026 · Disponible para revisión**

[Curso](../../README.md) · [Programa](../../docs/programa.md) · [Módulo anterior](../29-auditoria-controles/README.md)

## Prólogo: de la infraestructura al gobierno del riesgo

Este libro se diseñó con especial profundidad para quien no domina inicialmente la gestión de ciberseguridad: 50 capítulos de teoría progresiva (20,481 palabras de capítulos según conteo por espacios), 33 laboratorios de programación y análisis, 10 talleres, 20 plantillas y un proyecto integrado. Combina gestión empresarial, ingeniería y ciencia de datos. Los ejemplos de firma electrónica documental, RAG/IA, ERP y nómina se inspiran en funciones comunes que interesan al titular, **sin representar, evaluar ni revelar sistemas reales de AutomatizaML, Firmatraza, Deepquery, Indoor/Barca u otros**. 

Los marcos ISO se estudian por propósito, prácticas y relaciones usando fichas públicas oficiales, no se reproducen sus textos protegidos. Complementamos con las guías públicas NIST. Esto no es la norma, una auditoría acreditada, una SoA normativa completa ni asesoría legal/financiera. Consultar versiones licenciadas vigentes, autoridad competente y evidencia real antes de cualquier decisión productiva.

## Objetivos del libro

- Traducir objetivos de empresa en escenarios, activos, dueños, contexto, tolerancias y criterios de decisión.
- Aplicar estimación cualitativa y matemática: frecuencia, severidad, ALE, Poisson, Bayes, Monte Carlo, VaR, ES, excedencia, incertidumbre, dependencia y sensibilidad.
- Diseñar tratamiento, comparación costo/beneficio, restricciones, aceptación versionada y seguimiento.
- Elaborar BIA, RTO/RPO/MTPD/MBCO, mapa de dependencia y ruta crítica, capacidad y backlog, planes BCP/DRP, restore consistente, ejercicios y retorno.
- Entender cómo implementar un SGSI, SoA, controles, documentos, competencias, proveedores, KRI, auditoría interna y mejora, con preparación responsable hacia certificación.
- Integrar un caso reproducible con evidencia, limitaciones y decisiones ejecutivas. No confundir resultado de aula con autorización de producción.

## Cómo estudiar

Lee primero I y II incluso si dominas tecnología. III desarrolla probabilidad desde nivel inicial hasta simulación y cola; requiere Python y cálculo básico, puede repetirse tras revisar módulo 09. IV convierte resultados en decisiones. V opera a nivel de proceso antes que tecnología. VI–VII enlazan monitoreo y SGSI. VIII integra escenarios ficticios. El libro admite lectura autónoma (consultar módulos 14–29 para implementación técnica) y taller de 10 sesiones extensas con prácticas. Lee capítulo, predice resultado antes de ejecutar, compara con fórmula, modifica una copia, prueba negativos y explica límites. Los tiempos dependerán de experiencia. 

## Índice del libro

### I. Gobierno y método

- [01 · De la ciberseguridad técnica a la gestión empresarial](01-de-tecnica-a-gobierno.md)
- [02 · Riesgo, amenaza, exposición, vulnerabilidad, incidente e impacto](02-vocabulario-del-riesgo.md)
- [03 · Contexto, objetivos, partes interesadas y alcance](03-contexto-y-alcance.md)
- [04 · Gobierno, responsabilidades y las líneas de aseguramiento](04-gobierno-y-responsabilidades.md)
- [05 · Apetito, tolerancia, capacidad y límites operacionales](05-apetito-tolerancia-limites.md)
- [06 · Diseñar una metodología repetible de gestión de riesgos](06-ciclo-y-metodologia.md)

### II. Identificación y priorización

- [07 · Inventario, clasificación y ciclo de vida de los activos](07-inventario-y-clasificacion.md)
- [08 · Identificación de escenarios: entrevistas, talleres y evidencia](08-identificacion-de-escenarios.md)
- [09 · Diagramas Bow-tie, barreras y árbol de fallos](09-bowtie-y-barreras.md)
- [10 · Análisis cualitativo: escalas, anclas y entrevistas calibradas](10-estimacion-cualitativa.md)
- [11 · Matrices de riesgo: diseño, uso responsable y paradojas](11-matrices-y-sesgos.md)
- [12 · Severidad técnica, explotabilidad y priorización empresarial](12-severidad-vs-riesgo.md)

### III. Análisis cuantitativo

- [13 · Probabilidad, frecuencia y horizonte temporal](13-probabilidad-y-frecuencia.md)
- [14 · Datos escasos, evidencia, censura y estimación de parámetros](14-datos-e-incertidumbre.md)
- [15 · Impacto económico: anatomía de una pérdida](15-impacto-y-perdidas.md)
- [16 · Pérdida esperada anual (ALE), dispersión y decisiones](16-ale-y-esperanza.md)
- [17 · Modelos de distribuciones: triangular, lognormal y escenarios discretos](17-distribuciones-de-severidad.md)
- [18 · Simulación Monte Carlo: del escenario a miles de años virtuales](18-monte-carlo.md)
- [19 · Percentiles, VaR, Expected Shortfall y curvas de excedencia](19-var-es-y-excedencia.md)
- [20 · Convergencia, error Monte Carlo y riesgo del modelo](20-convergencia-y-error.md)
- [21 · Dependencia, correlación, causas comunes y agregación de cartera](21-dependencia-y-portafolio.md)
- [22 · Sensibilidad, incertidumbre de parámetros y análisis de estrés](22-sensibilidad-y-escenarios.md)

### IV. Tratamiento y trazabilidad

- [23 · Tratamiento, costo de controles, eficacia y priorización](23-tratamiento-y-costos.md)
- [24 · Registro de riesgos, aceptación formal y trazabilidad de decisiones](24-registro-y-aceptacion.md)

### V. Continuidad y recuperación

- [25 · Business Impact Analysis (BIA): comprender qué debe continuar](25-bia.md)
- [26 · RTO, RPO, MTPD/MAD, MBCO y ventanas de decisión](26-rto-rpo-mtpd.md)
- [27 · Grafo de dependencias, punto único de fallo y orden de recuperación](27-mapa-de-dependencias.md)
- [28 · Capacidad mínima, cola de trabajo y recuperación del atraso](28-backlog-y-capacidad.md)
- [29 · Estrategias de continuidad y arquitectura de recuperación](29-estrategias-continuidad.md)
- [30 · Backups, retención, restauración consistente y evidencia](30-backups-y-consistencia.md)
- [31 · Ejercicios de continuidad: tabletop, walkthrough, restore y ensayo integral](31-pruebas-y-ejercicios.md)
- [32 · BCP, DRP, IRP y runbooks: documentos que se pueden ejecutar](32-bcp-drp-runbooks.md)
- [33 · Gestión de crisis, personas y comunicación verificable](33-crisis-y-comunicacion.md)
- [34 · Sistema de gestión de continuidad del negocio e ISO 22301](34-gestion-de-continuidad-iso22301.md)

### VI. Indicadores y terceros

- [35 · KRI, KPI, KCI, métricas, semáforos y comunicación de incertidumbre](35-indicadores-y-tableros.md)
- [36 · Riesgo de terceros, cadena de suministro, contratos y estrategia de salida](36-riesgo-de-terceros.md)

### VII. SGSI, ISO, auditoría y mejora

- [37 · SGSI: qué es, para qué sirve y cómo se relacionan las normas ISO](37-sgsi-y-familia-iso.md)
- [38 · Arquitectura de ISO/IEC 27001: de contexto a mejora](38-clausulas-sgsi.md)
- [39 · Declaración de aplicabilidad (SoA), controles necesarios y justificación](39-declaracion-aplicabilidad.md)
- [40 · Diseño de controles, objetivos, familias y pruebas de efectividad](40-diseno-y-catalogo-controles.md)
- [41 · Arquitectura documental, política de seguridad, procedimientos y registros](41-politicas-y-documentacion.md)
- [42 · Competencia, seguridad de personas, cultura y gestión del cambio](42-personas-competencia-cambio.md)
- [43 · Evaluación de desempeño, auditoría interna y revisión por dirección](43-medicion-auditoria-revision.md)
- [44 · No conformidad, causa raíz, corrección, acción correctiva y mejora](44-mejora-y-causas.md)
- [45 · NIST CSF 2.0, perfiles, tiers y conexión con ERM](45-nist-csf-y-erm.md)
- [46 · Preparación para certificación, auditoría externa y límites de las afirmaciones](46-preparacion-certificacion.md)

### VIII. Casos y proyecto

- [47 · Caso empresarial: SaaS de firma electrónica y gestión documental](47-caso-documental-multitenant.md)
- [48 · Caso empresarial: RAG documental, agentes de IA y datos de terceros](48-caso-rag.md)
- [49 · Caso empresarial: ERP, nómina y continuidad de operaciones industriales](49-caso-erp-nomina.md)
- [50 · Proyecto final: un SGSI y programa de riesgo y continuidad desde cero](50-proyecto-libro.md)

## Laboratorios de programación

- [L01-trazabilidad · Mapa de activos y riesgos](laboratorios/L01-trazabilidad.md)
- [L02-matriz · Matriz ordinal y fronteras](laboratorios/L02-matriz.md)
- [L03-barreras · Fallas independientes y causa común](laboratorios/L03-barreras.md)
- [L04-frecuencia · Probabilidad y tasa](laboratorios/L04-frecuencia.md)
- [L05-cero-observados · Cero eventos no es cero riesgo](laboratorios/L05-cero-observados.md)
- [L06-bayes · Actualización Beta-Binomial](laboratorios/L06-bayes.md)
- [L07-perdidas · Componentes de pérdida CLP](laboratorios/L07-perdidas.md)
- [L08-ale · Esperanza y varianza compuesta](laboratorios/L08-ale.md)
- [L09-distribuciones · Familias de severidad](laboratorios/L09-distribuciones.md)
- [L10-monte-carlo · Simulador compuesto](laboratorios/L10-monte-carlo.md)
- [L11-cola · VaR y Expected Shortfall](laboratorios/L11-cola.md)
- [L12-convergencia · Error numérico y Wilson](laboratorios/L12-convergencia.md)
- [L13-dependencia · Pérdidas de cartera con causa común](laboratorios/L13-dependencia.md)
- [L14-sensibilidad · Tornado y límites](laboratorios/L14-sensibilidad.md)
- [L15-incertidumbre · Parámetros y predictiva](laboratorios/L15-incertidumbre.md)
- [L16-tratamiento · Costo y VAN hipotético](laboratorios/L16-tratamiento.md)
- [L17-cartera · Enumeración bajo restricciones](laboratorios/L17-cartera.md)
- [L18-transferencia · Deducible, cobertura y prima](laboratorios/L18-transferencia.md)
- [L19-aceptacion · Autoridad, plazo y evidencia](laboratorios/L19-aceptacion.md)
- [L20-ledger · Versiones y transacciones SQLite](laboratorios/L20-ledger.md)
- [L21-curva-bia · Impacto por tramos](laboratorios/L21-curva-bia.md)
- [L22-objetivos · Medición RTO, RPO y capacidad](laboratorios/L22-objetivos.md)
- [L23-grafo · Ruta crítica y dependencias](laboratorios/L23-grafo.md)
- [L24-backlog · Recuperación del atraso](laboratorios/L24-backlog.md)
- [L25-estrategias · Filtro de alternativas de continuidad](laboratorios/L25-estrategias.md)
- [L26-restore · Consistencia DB-objetos, SQLite real](laboratorios/L26-restore.md)
- [L27-ejercicio · Gate de ejercicio y cobertura](laboratorios/L27-ejercicio.md)
- [L28-kri · Semáforo, frescura y denominador](laboratorios/L28-kri.md)
- [L29-cobertura · Indicadores separados](laboratorios/L29-cobertura.md)
- [L30-terceros · Score, cobertura y criterio obligatorio](laboratorios/L30-terceros.md)
- [L31-soa · Trazabilidad de SoA local](laboratorios/L31-soa.md)
- [L32-documentos · Control de versiones de registros](laboratorios/L32-documentos.md)
- [L33-acciones · Estado y retest de acciones](laboratorios/L33-acciones.md)

## Kit de trabajo y anexos

- [Guía de implementación SGSI](anexos/J-implementacion-sgsi.md) · [Modelo cuantitativo explicado](anexos/K-modelo-cuantitativo.md)
- [Plan de continuidad de aula](anexos/L-plan-continuidad.md) · [Informe para dirección](anexos/M-informe-direccion.md)
- [20 plantillas CSV editables](plantillas/README.md) · [10 talleres longitudinales](anexos/F-talleres.md)
- [Catálogo de 82 invocaciones ejecutadas](anexos/A-python-ejecutados.md) · [132 tests individuales](anexos/B-regresion.md)
- [Catálogo complementario](anexos/C-catalogo-referencia.md) · [Recetas de diagnóstico](anexos/D-recetas.md)
- [38 verificaciones operativas pendientes](anexos/E-staging.md)
- [Evaluación](evaluacion.md) · [Soluciones](soluciones.md) · [Glosario](glosario.md) · [Fuentes oficiales y versiones](referencia/fuentes.md) · [Registro de pruebas](registro-pruebas.md)

## Reproducir

Desde la raíz del módulo, Python 3.12, sin dependencias externas ni red.

~~~bash
python3 -B -m unittest discover -s tests -v
python3 -B codigo/demo.py monte-carlo
python3 -B codigo/demo.py restore
python3 -B codigo/integrador.py
python3 -B codigo/gate.py
~~~

Los módulos de código separan [cuantificación](codigo/cuantitativo.py), [gobierno](codigo/gobierno.py), [continuidad](codigo/continuidad.py), [demostraciones](codigo/demo.py), [expediente](codigo/integrador.py) y [gate](codigo/gate.py). [Fixture](fixtures/caso.json), [resultados 33 demos](fixtures/demos-observadas.json) y [resultado integrado](fixtures/integrador-resultado.json). El gate técnico 33/71 PASA_LOCAL, 38 NO_EJECUTADO, PENDIENTE. Se validaron 132 pruebas (suite y una invocación por test), 82 invocaciones adicionales (214 registradas en ambos catálogos; suite incluida en 82). SQLite real en memoria, transacción CAS+rollback y backup/diferencias objetos. No se ejecutaron servicios nativos, auditoría formal ni continuidad operativa. 

### Resumen del caso de riesgo (no empresa real)

| Parámetro | Resultado |
|---|---:|
| ALE analítica | CLP 5.400.000/año |
| media MC (20.000, seed 30) | CLP 5.338.344/año |
| VaR95 | CLP 20.712.901 |
| ES95 | CLP 26.901.853 |
| P(L>20 M) | 5,445% |
| Wilson MC 95% | 5,139–5,768% |
| ALE objetivo hipotética | CLP 2.268.000/año |
| ruta crítica de recuperación ideal | 3,5 horas |
| vaciado 400 pendientes a 120/h, llegada 100/h | 20 horas |

Decisión del integrador HOLD: criterios críticos no probados, proveedor pendiente, SoA incompleta, continuidad no demostrada y límite del modelo excedido. No representa riesgo de proyectos reales; error MC no refleja incertidumbre de parámetros. La guía explica por qué estas diferencias son esenciales para dirigir riesgos.

**Siguiente módulo:** [31 — Legislación chilena y privacidad](../31-legislacion-privacidad/README.md).
