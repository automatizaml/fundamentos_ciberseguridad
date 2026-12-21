# Módulo 17 — Arquitectura web, modelado de amenazas y DevSecOps

[Curso](../../README.md) · [Programa](../../docs/programa.md) · [Módulo 16](../16-validacion-remediacion/README.md)

**Versión 0.17 — 20 de diciembre de 2026.** Inicio de la parte V: seguridad de aplicaciones. Disponible para revisión editorial.

## Propósito

Diseñar controles antes de escribir código, descubrir supuestos de confianza y comprobar la relación entre requisito, implementación, prueba y artefacto. El caso es un SaaS documental multitenant con portal web, reverse proxy, API, base, cola y worker, más la cadena repo/CI/registro/liberación. Se discuten decisiones aplicables a Python/FastAPI, Next.js, PostgreSQL, Docker y aplicaciones RAG sin instalar ni ejecutar esas plataformas.

Al finalizar podrás:

- Construir un DFD, clasificar datos, reconocer cruces de confianza y registrar hipótesis STRIDE.
- Convertir amenazas en requisitos y oráculos verificables sin confundir cobertura de código con cobertura de riesgo.
- Distinguir origen, CORS, autoridad del proxy, SSR/BFF, DTO, contexto de tenant y revalidación en workers.
- Examinar una baseline declarativa y distinguir SAST, SCA, SBOM y procedencia.
- Crear un ZIP real reproducible, reconciliar hashes y definir un gate que no apruebe evidencia incompleta.
- Diseñar decisiones de liberación progresiva, compatibilidad y recuperación con métricas explícitas.

Prerequisitos: módulos 04, 08, 10, 13 y 16; Python 3.12 recomendado (3.12.16 verificado), biblioteca estándar, terminal y directorio local de aula. No se requieren instalaciones, contenedores, credenciales ni red externa. El HTTP local abre un único servidor propio en 127.0.0.1 con puerto efímero; no requiere publicar un puerto.

## Ruta de aprendizaje

| Lección | Practicar | Programa |
|---|---|---|
| [17.01 — Arquitectura web y diagramas de flujo de datos](01-dfd.md) | [A](laboratorios/A-dfd.md) | [dfd.py](codigo/dfd.py) |
| [17.02 — Activos, clasificación y recorrido del dato](02-datos.md) | [B](laboratorios/B-datos.md) | [datos.py](codigo/datos.py) |
| [17.03 — STRIDE: hipótesis de amenazas y propiedades](03-stride.md) | [C](laboratorios/C-stride.md) | [stride.py](codigo/stride.py) |
| [17.04 — Priorización de diseño, incertidumbre y riesgo residual](04-riesgo.md) | [D](laboratorios/D-riesgo.md) | [riesgo.py](codigo/riesgo.py) |
| [17.05 — Trazabilidad de requisitos, controles y evidencias](05-trazabilidad.md) | [E](laboratorios/E-trazabilidad.md) | [trazabilidad.py](codigo/trazabilidad.py) |
| [17.06 — Arquitectura del navegador: origen, CORS y límites de confianza](06-origen.md) | [F](laboratorios/F-origen.md) | [origen.py](codigo/origen.py) |
| [17.07 — Reverse proxy, identidad del borde y reescritura de rutas](07-proxy.md) | [G](laboratorios/G-proxy.md) | [proxy.py](codigo/proxy.py) |
| [17.08 — SSR, BFF, frontend y proyección mínima de datos](08-proyeccion.md) | [H](laboratorios/H-proyeccion.md) | [proyeccion.py](codigo/proyeccion.py) |
| [17.09 — Contexto de identidad, multitenancy y trabajos asíncronos](09-contexto.md) | [I](laboratorios/I-contexto.md) | [contexto.py](codigo/contexto.py) |
| [17.10 — Segmentación y política de comunicación entre servicios](10-segmentos.md) | [J](laboratorios/J-segmentos.md) | [segmentos.py](codigo/segmentos.py) |
| [17.11 — Contrato HTTP y cabeceras defensivas verificadas localmente](11-http.md) | [K](laboratorios/K-http.md) | [http_local.py](codigo/http_local.py) |
| [17.12 — Configuración como código y baseline de contenedores](12-config.md) | [L](laboratorios/L-config.md) | [config.py](codigo/config.py) |
| [17.13 — SAST: análisis estático, oráculos y límites de inferencia](13-sast.md) | [M](laboratorios/M-sast.md) | [sast.py](codigo/sast.py) |
| [17.14 — SCA, dependencia fijada y aviso aplicable](14-sca.md) | [N](laboratorios/N-sca.md) | [sca.py](codigo/sca.py) |
| [17.15 — SBOM, relación transitiva e inventario entregado](15-sbom.md) | [O](laboratorios/O-sbom.md) | [sbom.py](codigo/sbom.py) |
| [17.16 — Artefactos reproducibles, hashes y promoción por contenido](16-artefacto.md) | [P](laboratorios/P-artefacto.md) | [artefacto.py](codigo/artefacto.py) |
| [17.17 — Procedencia, SLSA y cadena de confianza del build](17-procedencia.md) | [Q](laboratorios/Q-procedencia.md) | [procedencia.py](codigo/procedencia.py) |
| [17.18 — DevSecOps: pipeline, separación de privilegios y revisión](18-cicd.md) | [R](laboratorios/R-cicd.md) | [cicd.py](codigo/cicd.py) |
| [17.19 — Quality gate, evidencia vinculada y criterios de excepción](19-gate.md) | [S](laboratorios/S-gate.md) | [gate.py](codigo/gate.py) |
| [17.20 — Liberación progresiva, migración y rollback como decisiones de arquitectura](20-despliegue.md) | [T](laboratorios/T-despliegue.md) | [despliegue.py](codigo/despliegue.py) |
| [17.21 — Proyecto integrador: arquitectura y cadena DevSecOps del SaaS de aula](21-integrador.md) | [U](laboratorios/U-integrador.md) | [integrador.py](codigo/integrador.py) |

## Catálogos y anexos

- [A. Arquitectura, amenazas, riesgo y trazabilidad](anexos/A-dfd-amenazas.md): 85 expresiones.
- [B. Controles web y segmentación](anexos/B-web-controles.md): 79 expresiones.
- [C. DevSecOps, cadena de suministro y decisión](anexos/C-devsecops.md): 88 expresiones.
- [D. Comandos ejecutados](anexos/D-comandos.md): 102.
- [E. Referencias de plataforma](anexos/E-plataformas.md): 30 no ejecutadas.
- [F. Recetas de diagnóstico](anexos/F-recetas.md): 37.
- [Preparación interactiva](anexos/preparacion.py) para A–C.

## Fixtures de aula

[Descripción y reconciliación](fixtures/README.md) · [Arquitectura](fixtures/arquitectura.json) · [Amenazas](fixtures/amenazas.csv) · [Baseline](fixtures/config_declarativa.json) · [Avisos](fixtures/lock_avisos.json) · [Plan CI](fixtures/plan_ci.json) · [Build de referencia](fixtures/referencia_build.json)

## Plantillas editables

- [01-dfd.csv](plantillas/01-dfd.csv)
- [02-amenazas.csv](plantillas/02-amenazas.csv)
- [03-flujos-datos.csv](plantillas/03-flujos-datos.csv)
- [04-requisitos.csv](plantillas/04-requisitos.csv)
- [05-baseline.csv](plantillas/05-baseline.csv)
- [06-gate.csv](plantillas/06-gate.csv)
- [07-release.csv](plantillas/07-release.csv)
- [08-informe.md](plantillas/08-informe.md)

## Ejecución y verificación

Desde la raíz del módulo:

```bash
python3 -B -m unittest discover -s tests -v
python3 -B codigo/http_local.py
python3 -B codigo/artefacto.py
python3 -B codigo/integrador.py
```

175 métodos de prueba aprobados sin saltos. 21 programas, 21 laboratorios, 252 expresiones y 102 comandos ejecutados. La matriz de riesgo comprende nueve subcasos de un único método. ZIP de 1049 bytes en memoria, comprobado frente a manifiesto; ninguna extracción ni ejecución del ZIP. Tres solicitudes HTTP locales a rutas fijas; ninguna conexión externa.

**Resultado integrador:** 11 componentes, 10 flujos, nueve cruces y 10 amenazas. Cinco requisitos de 10 con evidencia PASA de modelo, tres no ejecutados y dos bloqueados; ocho de 10 checks del pipeline pasan, trazabilidad pendiente y procedencia bloqueada. Gate PENDIENTE; candidato distinto ARTEFACTO_DISTINTO. No se declara una aprobación de producción, certificación ASVS/SLSA, auditoría de aplicaciones o un despliegue real.

[Evaluación](evaluacion.md) · [Soluciones](soluciones.md) · [Glosario](glosario.md) · [Registro de pruebas](registro-pruebas.md) · [Referencias R273–R292](../../docs/referencias.md)

**Siguiente unidad:** [módulo 18 — Inyección SQL y seguridad de bases de datos](../18-seguridad-bases-datos/README.md).
