# 33. Syft, Trivy, Grype y vulnerabilidad aplicable

[Índice](README.md) · [Anterior](32-sbom.md) · [Siguiente](34-vex.md)

**Objetivo observable:** explicar el mecanismo y sus límites; contrasta igualdad de artifact, component, id y aprobación/vencimiento.

Generadores como Syft catalogan componentes de imagen/filesystem; escáneres como Trivy/Grype correlacionan inventario/config según fuentes de advisories, DB y versión. No son equivalentes a prueba de explotación ni a monitor runtime. Diferentes herramientas pueden tener distinto coverage, mapeo de CPE/purl, detección de binario, fechas de DB y política de severidad. Un resultado 0 hallazgos con DB ausente/desactualizada o archivo fuera de cobertura debería marcar pendiente, no aprobación. Un escaneo al construir e imagen fijada permite retest a medida que se actualizan avisos sin cambiar digest.

Pasos conceptuales:
1. Identificar imagen aprobada local y digest/plataforma; inventariar sin descargar otra por tag.
2. Ejecutar scanner con DB autorizada y vigente, alcance acordado, registrar herramienta, versión y fecha.
3. Revisar aplicabilidad del advisory a distribución/paquete, versión upstream vs revisión distro, fix disponible, actividad y configuración (módulo 15).
4. Clasificar bloqueante o revisión/exceptuado, conservar evidencia y vencimiento.
5. Reconstruir con material actualizado, generar nueva SBOM, nuevo digest, firma, retest y promover.

Ejemplo ficticio: 12 resultados, 8 medios, 3 altos, 1 crítico. Que uno sea alto no implica certeza de explotación; una correlación falsa requiere justificación. Una criticidad alta aplicable sin mitigación y con fix debe entrar en política de tratamiento. No publicar listas de paquetes de un cliente sin autorización. Los escáneres pueden necesitar cargar bases o analizar archivos confidenciales; usa copia propia aislada, sin subir datos a servicios externos. Aquí no están instalados ni se hacen consultas en vivo; el modelo VEX usa identificador LAB-22 no CVE real. Las sintaxis de referencia están marcadas no ejecutadas.

## Consolidación práctica

Realiza el [laboratorio 25](laboratorios/25-vex.md) con [código original](codigo/vex.py). Otra imagen o tiempo igual a expiry bloquean; excepción sin evidencia bloquea. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R576, R577, R578, en [referencias](../../docs/referencias.md).
