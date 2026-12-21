# 31. Registry, tags, digest, referrers, autenticación y promoción

[Índice](README.md) · [Anterior](30-backup.md) · [Siguiente](32-sbom.md)

**Objetivo observable:** explicar el mecanismo y sus límites; compara digest, source commit, builder, buildType y materiales.

Registry almacena blobs content-addressed y manifests agrupados por repositorio; distribución realiza operaciones de descarga/carga y referencias conforme al protocolo e implementación. Tags son referencias humanas mutables excepto políticas específicas; digest es identificador de bytes. Un registro autenticado con TLS no demuestra que imagen fue construida por fuente confiable. Pull con digest reduce riesgo de sustitución de tag, pero requiere verificar que dicho digest esté aprobado y provenga de autor/build adecuado. No confundir credencial del registro con credencial del runtime.

~~~text
build -> digest D y evidencias (SBOM, firma, procedencia)
   -> registry con permisos push acotados
   -> verificador lee D y evidencias
   -> promoción aprobada de D (no rebuild/re-tag ciego)
~~~

Un índice puede vincular artefactos asociados vía subject/referrers cuando registro y herramientas lo soportan; versiones anteriores pueden usar convenciones alternativas. La existencia de un referrer no asegura firma válida ni que su subject sea imagen esperada; verifica digest, identidad, forma, vigencia/política y fuente. Imágenes y attestations pueden tener retención, borrado y GC distintos. Retener artefacto de rollback sin mantener también evidencia, compatibilidad DB y acceso puede impedir release seguro.

Configura permisos separados: identidad de build con push sólo al repositorio requerido, verificación/despliegue con pull, revocación y auditoría. No habilites registro inseguro salvo entorno de laboratorio específicamente diseñado, no aquí. No enviar material real desde equipo de pruebas. Este módulo no conecta a registro. El programa procedencia compara campos simbólicos de un subject y commit; no hace HTTP ni verifica autenticación registry.

## Consolidación práctica

Realiza el [laboratorio 23](laboratorios/23-procedencia.md) con [código original](codigo/procedencia.py). Cambiar source o builder falla aunque otros campos válidos; no firma por sí misma. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R524, R525, R572, en [referencias](../../docs/referencias.md).
