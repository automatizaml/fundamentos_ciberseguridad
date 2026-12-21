# 17.21 — Proyecto integrador: arquitectura y cadena DevSecOps del SaaS de aula

[Índice](README.md) · [Laboratorio U](laboratorios/U-integrador.md)

**Objetivo:** relacionar amenazas, controles, materiales de build y decisión de entrega, preservando los límites de cada evidencia.

El proyecto combina diseño conceptual del portal documental del módulo 16 con un pipeline de Python completamente local. Las pruebas contrastan un DFD de 11 nodos, 10 flujos y 9 cruces de confianza; diez amenazas STRIDE; diez requisitos con pruebas planificadas; modelos de configuración, identidades y proyección; análisis AST de fuente fija; composición y SBOM simplificado; un ZIP real de 4 miembros en memoria; declaración de procedencia; plan de jobs; gate de controles.

```mermaid
flowchart TD
    D[DFD y amenazas] --> R[Requisitos y trazabilidad]
    R --> M[Modelos de control]
    S[Fuente mínima de aula] --> A[AST y lock]
    A --> B[SBOM y ZIP reproducible]
    B --> P[Declaración de procedencia]
    C[Plan CI/CD] --> G[Gate de revisión y artefacto]
    M --> G
    P --> G
    G --> E[PENDIENTE: faltan evidencias]
```

El empaquetado no contiene el servidor HTTP ni el portal anterior: incluye una función estado mínima, metadatos sintéticos de dependencias y un README. El análisis AST se aplica a los bytes que incluye app.py. Las otras comprobaciones verifican modelos de arquitectura asociados como ejercicio, no software dentro de la imagen. El gate de diseño no demuestra runtime del ZIP y nunca lo ejecuta. La demostración HTTP de K es separada, real pero limitada a tres rutas propias loopback sin TLS. No instala Nginx, Next.js, FastAPI, Docker, Postgres, CI alojada ni conecta a servicios.

| Control | Resultado local | Límite |
|---|---|---|
| DFD | PASA | consistencia de diagrama y reglas derivadas |
| trazabilidad | PENDIENTE | 5 de 10 requisitos de modelo |
| config | PASA | objeto declarativo, no runtime |
| SAST | PASA | solo reglas AST definidas |
| SCA | PASA | avisos sintéticos exactos |
| SBOM | PASA | reconciliación de metadatos de aula |
| archivo | PASA | miembro y digest de ZIP |
| procedencia | BLOQUEADO | sin autenticidad externa |
| CI/CD | PASA | plan declarativo, no jobs de plataforma |
| contrato | PASA | selección de datos, origen y DTO simbólicos |

Ocho de diez checks del modelo PASA; una compuerta no es un porcentaje de seguridad. El resultado es PENDIENTE. Un candidato de digest diferente da ARTEFACTO_DISTINTO. La declaración es consistente con archivos, pero una fuente de procedencia no autenticada no acredita builder. Se distingue evidencia exacta del ZIP y evidencia parcial de diseño de otros componentes. No asignar nivel SLSA ni conformidad ASVS.

## Extender hacia un SaaS propio

Antes de introducir nube/CI real, verificar por separado el modelo de amenazas del proyecto real (sin publicar secretos o infraestructura), fuente aprobada, SBOM runtime, autenticación de servicios, transacciones y autorización de DB/identidad, controles de cola, pruebas de navegador, caché y headers efectivos, recuperación y telemetría. Integrar estos requisitos como pruebas independientes de la política. Para aplicaciones RAG, incluir flujo documental hasta embeddings y modelo, herramientas y autorización al ejecutar; para firma electrónica, separar contenido y evidencias/documentos. No se evalúa ningún sistema de Luciano ni cuenta de producción.

**Entrega:** diagrama y registro de amenazas, matriz de requisitos con pendientes, manifiesto y digest, resultado del pipeline, plan de revisión humana y dos pruebas adicionales propuestas. Diferenciar resultado reproducible, hipótesis de control y responsabilidad de aprobación. Referencias R273–R292 y módulos 11–16.
