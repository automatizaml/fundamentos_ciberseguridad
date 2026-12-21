# 17.18 — DevSecOps: pipeline, separación de privilegios y revisión

[Índice](README.md) · [Laboratorio R](laboratorios/R-cicd.md)

**Objetivo:** diseñar un flujo de entrega que separe ejecución de código no confiable, construcción revisada y decisión de promoción.

CI integra cambios y obtiene evidencia reproducible; CD describe entrega o despliegue según el proceso. DevSecOps incorpora requisitos, controles y evidencia durante todo el ciclo. No es instalar un scanner al final. El NIST SSDF v1.1 recomienda preparar la organización, proteger software, producir software seguro y responder a vulnerabilidades; SAMM orienta madurez. En un equipo pequeño estos pasos pueden convertirse en revisión de amenazas para cambios relevantes, controles automatizados, revisión humana de decisiones y retroalimentación de incidentes.

```mermaid
flowchart LR
    P[Propuesta de cambio] --> V[verify, ámbito de lectura]
    V --> R[Revisión y fuente aprobada]
    R --> B[build artefacto concreto]
    B --> G[gate evidencia + digest]
    G --> H[Revisión humana de liberar]
```

Un pull request de origen externo puede contener código no revisado. El job que lo verifica no debería recibir permisos de escritura ni secretos de despliegue. El resultado de verificar una fuente no se reutiliza automáticamente para promover artefacto construido de otra revisión, ni se consumen artefactos de origen no confiable en un contexto privilegiado. El build opera sobre fuente aprobada, no simplemente sobre artefactos suministrados por el job anterior. Establecer reglas de protección, revisión y promoción independientes. En GitHub Actions revisar distinciones de eventos y permisos, configuración de entornos, protección de refs, runners y acciones de terceros; fijar referencias por SHA completo revisado en vez de tags móviles (R291). El SHA fija bytes de acción en su contexto, no demuestra que sean seguros. Revisar dependencias de la acción, runtime y actualizaciones.

## Modelo declarativo

cicd.py especifica tres jobs verify, build y gate, dependencias exactas, etiquetas de confianza y permiso contents:read. Las acciones se mantienen vacías en la configuración de aula; el validador comprueba solo forma owner/action@SHA40 si se agrega una referencia simbólica. Una cadena hex como a repetida 40 veces no identifica una acción real ni debe copiarse a un workflow. No crea workflows ejecutables bajo .github, no llama GitHub Actions ni instala herramientas. El grado de confianza es una declaración de diseño, no un control aplicado por una plataforma.

La validación del plan detecta job inesperado, dependencia ausente, cambio de confianza, permiso ampliado o referencia móvil. Una revisión real necesita además identificar permisos de job efectivos y recursos del runner, aislamiento, scripts, caché, variables y secretos, procedencia, ramas protegidas y autorización de actores. El gate de aula sigue bloqueando si faltan controles, aunque el plan textual sea correcto.

**Actividad:** modifica la declaración de verify y solicita contents:write. Compara la regla que falla y justifica rechazo. Distingue validez de sintaxis, seguridad declarada y ejecución real. Referencias R255, R277, R290, R291.
