# Anexo G — Patrones de pipeline y herramientas (no ejecutados)

Estos patrones ilustran secuencia de trabajo, no son workflow activo, no tienen endpoints ni permisos/productivos. Usar sólo artefactos propios sintéticos, entorno aislado, DB del scanner autorizada y ya preparada. No descargar ni instalar ni invocar acciones de terceros sin revisión. Nunca sustituir placeholders con destinos reales durante aula.

| Etapa | Actor | Entrada | Evidencia | Bloquear cuando |
|---|---|---|---|---|
| PR | runner efímero read-only | commit candidato | tests y lints | falla, skipped o no evidencia |
| revisión | owner | código, Dockerfile, lock, workflow | commit aprobado | falta revisión de control crítico |
| construcción | builder aislado | materiales exactos | manifest/index digest D | material no aprobado |
| catalogar | generador autorizado | artefacto D local | SBOM por plataforma | cobertura no evaluada |
| escanear | scanner en red aislada | SBOM/imagen D + DB autorizada previa | fecha DB, findings | DB no disponible o política falla |
| atestación | identidad build | D, fuentes/materiales | provenance | subject/source/builder no concuerda |
| firma | identidad release | D + evidencias | firma/bundle | identidad o issuer inesperado |
| verificar | actor independiente | D + bundle, SBOM, provenance | resultados positivos/negativos | evidencia inválida o ausente |
| staging | operador VM | D | health/negativos/restore | criterio crítico falla |
| promoción | actor separado | digest D y aprobación | estado/acta | digest diferente o revisión stale |

## Esqueleto conceptual de permisos (NO archivo .github/workflows)

~~~yaml
# Ilustrativo; no jobs ejecutables ni acciones reales
permissions:
  contents: read
# PR: no secrets, runner efímero no productivo.
# Release protegido: job específico con autoridad limitada.
# OIDC sólo cuando proveedor y claims estén aprobados:
# permissions:
#   contents: read
#   id-token: write
~~~

Una declaración permissions no limita credenciales ya presentes en runner persistente. Revisar configuración de repositorio, environments, ramas, actions y proveedor. No usar pull_request_target con código no confiable. Fijar cada action a SHA completo real revisado en adopción, no los SHAs ficticios del modelo. No se crea pipeline activo.

## Consultas de herramienta y ejemplos de análisis local

El catálogo C muestra ayuda/versión sin red. En una VM aislada que ya cuenta con las herramientas y un OCI layout propio exportado de manera autorizada, se puede preparar la siguiente prueba específica; no se ha ejecutado:

~~~bash
# ruta de un OCI layout propio, no imagen ajena ni registry
syft oci-dir:./layout-aula -o cyclonedx-json > sbom-aula.json
# DB local verificada y vigente previamente; no actualizar en entorno aislado
GRYPE_DB_AUTO_UPDATE=false grype sbom:./sbom-aula.json -o json > findings-aula.json
~~~

Antes de la operación confirma sintaxis, edición, destino, configuración de fuente, comportamiento de actualización y versión/fecha de DB. Si la herramienta necesita red, falta DB o layout no es reconocido, aborta y registra NO_EJECUTADO. El ejemplo no acredita soporte concreto en este entorno (no hay Syft/Grype). Un scanner de imagen puede omitir código enlazado estáticamente; contrastar con materiales de build. Trivy admite targets y opciones de DB/offline según edición; usar ayuda y la documentación vinculada, no descargar en producción. Para verificar Cosign usa formato de bundle y verificación offline soportados por la edición; identidad/issuer específicos y trust root revisada; no aceptar flags para saltar verificación. No ejecutar sign/verify de un registry real en el curso. La [firma de aula](../codigo/firma.py) es Ed25519 de biblioteca, no una firma Cosign interoperable.

## Retención y promoción

Retener D, manifests de plataformas, SBOM/firma/procedencia y commit/materiales al menos durante ventana de operación y recuperación definida por owner. Verificación y release no pueden separarse de digest; no volver a build desde tag. Reversión requiere digest anterior aprobado disponible, compatibilidad de DB, restore, y retest. La evidencia de aceptación es independiente de la existencia física de imagen.
