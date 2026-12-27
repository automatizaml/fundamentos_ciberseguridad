# Arquitectura de despliegue y escalones de madurez

## Matriz de configuraciones
| Capa | Local probado | Staging propuesto (no ejecutado) | Producción a diseñar |
|---|---|---|---|
| host | Linux executor | VM Linux propia, acceso limitado | baseline, firewall cloud/host, parches, inventario |
| cliente | HTTPX ASGI y TLS loopback | cliente local por Nginx TLS | navegador/BFF/API, protección CSRF si cookies |
| red | sin red ASGI, socket loopback TLS | private + edge, API no publicada | edge separado, VPC/VPN, DB privada, egress |
| identidad | seis usuarios random fixture | mismo modelo para prueba | IdP/OIDC, MFA, onboarding/recovery/offboarding |
| DB | SQLite WAL/backup, CAS | adaptador PostgreSQL/RLS candidato | PG privado, pool, backup/PITR, migraciones |
| documentos | texto cifrado dentro DB | igual para fixture | objeto versionado, cuarentena, AV, link autorizado |
| llaves | fichero privado separadas por propósito | bind privado | KMS/KEK, por tenant según riesgo, recuperación |
| observabilidad | métricas de proceso/audit HMAC | Prometheus tmpfs, Nginx candidato | SLI, SIEM, alertas, evidencia/anclas independientes |
| continuidad | snapshot sellado, restore quarantined | test PG y derivados pendiente | dominio de falla separado, RTO/RPO medidos |
| gobierno | gate y fuentes, no evaluación legal | QA y revisión de responsables | SGSI, derechos, contratos, formalidades, revisión |

## Qué verificar primero en VM
No publicar puertos ni usar dominios reales para aprender. Confirmar recursos, UID/GID, red y filesystem; capa TLS y CA propia; build (digest, lock, revisión); compose YAML renderizado; rol no root y restricciones de contenedor efectivas; health/readiness; prueba cliente con A/B; revisar logs minimizados. Staging PG separado requiere seed con rol temporal y revocación. El código no permite que el restore habilite un candidato. Cumplimiento exige evidencia nativa y resultados reales, los ensayos de aula no bastan.

## Diagrama de producción conceptual (no despliegue)
~~~mermaid
flowchart LR
 U[Usuario] --> DNS[DNS / TLS / edge]
 DNS --> A[API replicada y BFF]
 I[IdP MFA] --> A
 A --> P[(PG privado / RLS)]
 A --> O[(Object store versionado)]
 A --> K[KMS]
 P --> Q[Outbox y worker]
 Q --> O
 Q --> V[Índice con ACL]
 A --> M[Logs y métricas mínimos]
 M --> S[SOC / alertas]
 P --> B[Backup y PITR independientes]
 O --> B
 B --> R[Restore aislado]
~~~

Antes de incorporar una pieza, definir amenaza, secreto, rol, dependencia, egress, datos, pruebas, propietario y rollback. Una API replicada sin diseño de sesión y rate limit distribuidos puede empeorar control; un índice con filtro opcional puede revelar datos. No usar tags móviles ni credenciales de administración en runtime.
