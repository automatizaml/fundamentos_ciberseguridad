# Lección 39 — Google Cloud: organización, proyectos, service accounts, VPC y KMS

[Índice](README.md) · [Anterior](38-azure.md) · [Siguiente](40-oci-vps.md)

Mapa: organization/folders/projects y Organization Policy, Cloud IAM allow/deny y roles, service accounts/Workload Identity Federation; VPC y firewall, VM/Cloud Run o GKE según tipo de workload, Cloud SQL, Cloud Storage, Cloud KMS/Secret Manager, Cloud Audit Logs y Security Command Center. Los recursos globales, regionales y zonales varían; por ejemplo redes VPC tienen ámbito propio y subredes regionales según documentación. No suponer que project es tenant SaaS, ni que servicio gestionado elimina autorización de negocio. Los roles básicos owner/editor/viewer suelen ser demasiado amplios para aplicaciones: evalúa rol predefinido estrecho/ custom cuando necesario.

Para Deepquery ficticio, workload con SA dedicada lee sólo bucket autorizado y consulta vector/DB y LLM según política, CI externo con federación y condition de atributos/subject de repositorio. La impersonación y capacidad de adjuntar service account deben controlarse (poder actuar como identidad amplía efectos). No crear/descargar claves permanentes si mecanismo de workload satisfactoriamente soportado. GCP IAM evalúa principal/recurso/policy y condiciones por servicio; deny policy tiene alcance específico; no aplicar JSON AWS. IAM de objeto y cifrado/ubicación/retención del bucket son capas distintas. Private Service Connect/private access y DNS requieren diseño.

Para integración analítica BigQuery de Odoo, conector usa datos mínimos autorizados, staging sintético, rol de extracción y destino acotado, transport seguro, clasificación y residencia revisadas; no envío real de documentos/nómina. Catálogo gcloud sólo sintaxis o describir recurso ficticio preexistente en proyecto autorizado; no listar credenciales ni activar servicios. El modelo Ed25519 demuestra claims de aula, no Workload Identity Federation.

## Práctica y evidencia

- [Laboratorio 06: federacion](laboratorios/06-federacion.md) · [Código](codigo/federacion.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R606, R610, R621, R644 en el [catálogo de fuentes](../../docs/referencias.md).
