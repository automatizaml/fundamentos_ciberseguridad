# Glosario técnico

[Índice](README.md)

| Término | Definición en contexto |
|---|---|
| IaaS/PaaS/SaaS | Capas de servicio con diferente responsabilidad de operación |
| Landing zone | Base organizacional, identidad, red y políticas de gobierno |
| Control plane | API/configuración y estado administrativo |
| Data plane | Interacción con datos y tráfico de aplicación |
| IAM | Gestión de identidad y autorización |
| Principal | Sujeto humano o workload que solicita acción |
| Scope | Alcance del permiso a recursos/entorno |
| RBAC / ABAC | Acceso según roles / atributos y condiciones |
| STS | Servicio de credenciales temporales; semántica por proveedor |
| OIDC | Protocolo de identidad sobre OAuth 2.0 |
| Issuer / audience / subject | Emisor, receptor previsto e identidad de claim |
| JIT | Elevación justo a tiempo, limitada y registrada |
| Break-glass | Acceso excepcional de recuperación supervisado |
| VPC / VNet / VCN | Red lógica virtual, con alcance distinto por proveedor |
| CIDR | Prefijo IP y longitud para representar bloque o ruta |
| LPM | Selección por prefijo más específico |
| SG / NSG / NACL | Controles de red con evaluación distinta |
| NAT | Traducción de direcciones, no autorización de aplicación |
| Private endpoint | Acceso a servicio mediante conectividad privada, sujeto a DNS y políticas |
| Metadata | Información de instancia y a veces identidad de workload |
| Egress | Tráfico saliente y su control |
| WAF | Filtro de solicitudes web en capa aplicación |
| Object storage | Almacenamiento por objeto y clave, no filesystem equivalente |
| SAS / presigned URL | Delegación temporal de acceso a operación/recurso |
| AEAD | Cifrado autenticado con datos asociados |
| AAD | Contexto autenticado no cifrado por AEAD |
| DEK / KEK | Clave de datos / clave de envoltura |
| KMS / HSM | Servicio gestión de claves / módulo criptográfico de hardware |
| Rewrap | Proteger DEK con otra KEK sin recifrar todo el objeto |
| WORM | Escritura única, múltiples lecturas; retención según mecanismo |
| Hold | Bloqueo de disposición por obligación o proceso |
| CSPM / CNAPP | Gestión de postura / plataforma de protección cloud-native |
| IaC | Declaración versionada de infraestructura |
| State | Asociación estado/control recursos declarados |
| CAS | Compare-and-swap, escritura bajo expectativa de versión |
| Drift | Diferencia entre intención y estado observado |
| SLI / SLO / SLA | Indicador, objetivo y acuerdo de nivel de servicio |
| RPO / RTO | Pérdida temporal tolerada / tiempo objetivo de recuperación |
| Fencing | Exclusión efectiva del escritor anterior antes de promoción |
| Quorum | Mayoría o regla suficiente para una decisión |
| DR | Recuperación ante desastre |
| Snapshot | Captura de estado; consistencia y aislamiento deben demostrarse |
| Checkpoint | Referencia independiente a estado/posición de un registro |
| FinOps | Gestión colaborativa de consumo, valor y costos tecnológicos |
