# Módulo 23 — Seguridad cloud, VPS, IAM y continuidad

[Curso](../../README.md) · [Programa](../../docs/programa.md) · [Anterior: contenedores](../22-seguridad-contenedores/README.md)

**Versión 0.23 · 21 de diciembre de 2026 · disponible para revisión.** 46 lecciones, 32 laboratorios Python originales, 153 pruebas automatizadas, 218 comandos ejecutados y 94 referencias. Énfasis en arquitecturas pequeñas y escalables con VPS Linux, Docker Compose, SaaS multitenant y servicios gestionados.

El objetivo no es elegir un proveedor ganador ni memorizar su consola. Es comprender fronteras de responsabilidad, decisiones de autorización, rutas y conectividad, custodia de datos y claves, infraestructura reproducible y recuperación medible. Se comparan VPS tradicionales, AWS, Azure, Google Cloud y Oracle Cloud. Se aplican conceptos a Firmatraza, Deepquery y Odoo con datos y arquitecturas **ficticios**, sin evaluar sus activos reales.

## Competencias

- Construir inventario y responsabilidades por plano y tipo de servicio.
- Evaluar IAM, RBAC/ABAC, federación, MFA, JIT, credenciales temporales y mínimo privilegio.
- Diseñar segmentación, rutas, reglas de proveedor/host, metadata, egreso, TLS y almacenamiento privado.
- Entender cifrado de sobre, contexto autenticado, KMS, secretos, rotación, retención y residencia.
- Razonar trazabilidad, CSPM, IaC, plan, state, drift y aprobación.
- Medir SLO, RPO/RTO, disponibilidad, replicación, fencing, restore, costo y gestión de incidentes.
- Integrar evidencias positivas/negativas y diferenciar decisión pedagógica de validación de producción.

## Ruta sugerida

| Bloque | Lecciones | Entregable |
|---|---|---|
| I. Fronteras e identidad | 01–09 | Inventario, RACI, matriz IAM |
| II. Redes y cargas | 10–16 | Topología, flujos, acceso privado y egreso |
| III. Datos, claves y custodia | 17–23 | Diseño de objeto, envelope, rotación, retención y ubicación |
| IV. Trazabilidad e IaC | 24–28 | Registro, postura, diff, autorización del plan |
| V. Continuidad y finops | 29–36 | SLO, restore, cronología y presupuesto |
| VI. Plataformas y casos | 37–46 | Comparativa, casos, migración y gate |

Prerrequisitos: módulos 03–12, 14–22, Python, lectura de JSON. Estimación propuesta de estudio: 65–90 horas según experiencia. Ejecutar sin privilegios desde este directorio. Python 3.12, cryptography y SQLite; dependencias disponibles en el entorno verificado. No instalar software automáticamente. No se usan credenciales ni cuentas cloud. Todos los ejemplos de CLI cloud son referencias pendientes; HCL no ejecutado. Para reproducción, seguir [registro](registro-pruebas.md) y [pauta de seguridad](../../docs/seguridad-laboratorios.md).

## Lecciones (46)

1. [Cloud, VPS, IaaS, PaaS y SaaS: fronteras de responsabilidad](01-modelos.md)
2. [Plano de administración, control, datos y recuperación](02-planos.md)
3. [Evaluar VPS y proveedores: dominios de fallo, soporte y capacidad](03-vps.md)
4. [Landing zone: cuentas, proyectos, suscripciones y guardrails](04-organizacion.md)
5. [IAM: principal, recurso, acción, contexto y decisión efectiva](05-iam.md)
6. [RBAC, ABAC, grupos, roles especiales y separación de deberes](06-rbac-abac.md)
7. [Roles, STS, credenciales temporales y delegación de autoridad](07-sesiones.md)
8. [Federación OIDC de workloads: issuer, audience, subject y claims](08-federacion.md)
9. [MFA, acceso administrativo JIT y break-glass](09-mfa-jit.md)
10. [VPC/VCN/VNet: redes virtuales, subredes y dominios de confianza](10-topologia.md)
11. [Tablas de rutas, gateway, NAT, private subnets e IPv6](11-routing.md)
12. [Security groups, NACL, NSG, seguridad de proveedor y host](12-firewall.md)
13. [Segmentación de servicios, red administrativa y Zero Trust](13-segmentacion.md)
14. [Endpoints privados, DNS, TLS, VPN y acceso sin IP pública](14-privados.md)
15. [Identidades de instancia, metadata y protección de workloads](15-metadata.md)
16. [DNS, proxy, balanceadores, TLS, WAF y protección DDoS](16-frontdoor.md)
17. [Object storage, buckets, ACL, políticas, prefijos y tenants](17-objetos.md)
18. [Acceso temporal a objetos: URL prefirmada/SAS y delegación limitada](18-enlaces.md)
19. [Cifrado en tránsito y reposo, DEK/KEK y envelope encryption](19-cifrado.md)
20. [KMS, HSM, jerarquía de claves, permisos y rotación](20-kms.md)
21. [Secret managers, identidad de servicio, versiones y rotación segura](21-secretos.md)
22. [Versionado, Object Lock, backups inmutables y recuperación](22-retencion.md)
23. [Clasificación, residencia, transferencias, backups y proveedores](23-datos-residencia.md)
24. [Audit logs cloud, CloudTrail, Activity Log y Cloud Audit Logs](24-auditoria.md)
25. [CSPM, CNAPP, inventario, exposición y verificación continua](25-postura.md)
26. [Infraestructura como código: declarativo, plan, apply y fronteras](26-iac.md)
27. [Terraform/OpenTofu state, locking, versiones y secretos](27-state.md)
28. [Deriva de infraestructura, idempotencia, cambios y aprobación](28-drift.md)
29. [SLA, SLO, SLI, presupuestos de error y dependencias](29-disponibilidad.md)
30. [Regiones, zonas, datacenters y dominios de fallo independientes](30-zonas.md)
31. [Replicación síncrona/asíncrona, quorum, lag y fencing](31-replicacion.md)
32. [Recuperación ante desastre: backup/restore, pilot light, warm standby](32-dr.md)
33. [Ejercicio de backup y restore coherente de base y documentos](33-restore-db.md)
34. [Snapshots, imágenes, backups, cifrado de discos y borrado](34-snapshots.md)
35. [Presupuesto operativo, límites, cuotas y seguridad de consumo](35-costos.md)
36. [Incidentes cloud: credenciales, configuración, snapshots y contención](36-incidentes.md)
37. [AWS como caso de referencia: cuentas, IAM, VPC, EC2, S3 y KMS](37-aws.md)
38. [Azure como caso de referencia: Entra, RBAC, VNet y Key Vault](38-azure.md)
39. [Google Cloud: organización, proyectos, service accounts, VPC y KMS](39-gcp.md)
40. [Oracle Cloud y VPS tradicionales: traducir controles sin confundir servicios](40-oci-vps.md)
41. [Caso Firmatraza: seguridad de VPS, documentos y evidencias](41-firma.md)
42. [Caso Deepquery: RAG, identidad de workloads, datos y egreso](42-deepquery.md)
43. [Caso Odoo, nómina y multicompañía: VM/DB/filestore y continuidad](43-odoo.md)
44. [Migración de VPS y plan de salida: portabilidad y lock-in](44-migracion.md)
45. [Taller IaC sin proveedores cloud: validación de intención y plan](45-iac-taller.md)
46. [Expediente final: arquitectura, IAM, red, secretos, DR y gate](46-integrador.md)

## Laboratorios (32)

1. [responsabilidad](laboratorios/01-responsabilidad.md)
2. [inventario](laboratorios/02-inventario.md)
3. [guardrails](laboratorios/03-guardrails.md)
4. [iam](laboratorios/04-iam.md)
5. [delegacion](laboratorios/05-delegacion.md)
6. [federacion](laboratorios/06-federacion.md)
7. [acceso_admin](laboratorios/07-acceso_admin.md)
8. [cidr](laboratorios/08-cidr.md)
9. [rutas](laboratorios/09-rutas.md)
10. [firewall](laboratorios/10-firewall.md)
11. [flujos](laboratorios/11-flujos.md)
12. [egreso](laboratorios/12-egreso.md)
13. [metadatos](laboratorios/13-metadatos.md)
14. [objetos](laboratorios/14-objetos.md)
15. [enlace](laboratorios/15-enlace.md)
16. [envelope](laboratorios/16-envelope.md)
17. [llaves](laboratorios/17-llaves.md)
18. [rotacion](laboratorios/18-rotacion.md)
19. [retencion](laboratorios/19-retencion.md)
20. [datos](laboratorios/20-datos.md)
21. [audit](laboratorios/21-audit.md)
22. [postura](laboratorios/22-postura.md)
23. [plan](laboratorios/23-plan.md)
24. [state](laboratorios/24-state.md)
25. [drift](laboratorios/25-drift.md)
26. [disponibilidad](laboratorios/26-disponibilidad.md)
27. [failover](laboratorios/27-failover.md)
28. [continuidad](laboratorios/28-continuidad.md)
29. [restore](laboratorios/29-restore.md)
30. [presupuesto](laboratorios/30-presupuesto.md)
31. [incidente](laboratorios/31-incidente.md)
32. [gate](laboratorios/32-gate.md)

## Anexos y herramientas

- [A — 65 ejecuciones de demos, clases y suite](anexos/A-comandos-ejecutados.md)
- [B — 153 ejecuciones individuales de pruebas](anexos/B-regresion.md)
- [C — 125 consultas CLI cloud/IaC de referencia, NO ejecutadas](anexos/C-consultas.md)
- [D — 71 recetas diagnósticas](anexos/D-recetas.md)
- [E — 26 verificaciones de staging pendientes](anexos/E-staging.md)
- [F — 8 talleres integradores razonados](anexos/F-talleres.md)
- [G — equivalencias y decisiones entre proveedores](anexos/G-equivalencias.md)
- [HCL local de intención, no ejecutado](referencia/README.md)
- [Plantillas CSV de trabajo](plantillas/README.md)
- [Glosario](glosario.md) · [Evaluación](evaluacion.md) · [Soluciones comentadas](soluciones.md) · [Registro de pruebas](registro-pruebas.md)
- [Referencias R598–R691](../../docs/referencias.md)

## Ejecución rápida

~~~bash
python3 -B codigo/envelope.py
python3 -B codigo/restore.py
python3 -B codigo/gate.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -v
~~~

Resultado observado: 153 pruebas OK. Matrices IAM y de flujos incluyen 116 subcasos internos (no contados como pruebas adicionales). Gate: 31/57 PASA_LOCAL, 26 NO_EJECUTADO, PENDIENTE. Estos resultados **no** equivalen a controles verificados en AWS, Azure, GCP, OCI o cualquier VPS. Se verificaron criptografía de biblioteca, cálculo IP, datos y mecanismos locales; el resto son modelos acotados. No se conectó, modificó ni facturó ningún recurso cloud.

**Siguiente unidad:** [módulo 24 — Monitoreo, logs, sincronización y detección](../24-monitoreo-deteccion/README.md).
