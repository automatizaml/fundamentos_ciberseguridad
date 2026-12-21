# Lección 24 — Audit logs cloud, CloudTrail, Activity Log y Cloud Audit Logs

[Índice](README.md) · [Anterior](23-datos-residencia.md) · [Siguiente](25-postura.md)

Los registros del plano cloud permiten investigar quién realizó API de configuración y, según servicio/tipo de evento/config, acceso a datos. AWS CloudTrail distingue management/data events y otros modos; no asumir cobertura total por historial de consola. Azure Activity Log se centra en operaciones de control y logs de recursos requieren configuración según servicio; Google Cloud Audit Logs tiene tipos Admin Activity, Data Access y otros con defaults distintos. OCI Audit registra eventos de API soportados. Revisa regiones, cuentas, retención, export y cobertura de data-plane, integridad, acceso y pérdidas. Logs pueden tener actor, IP, resource ID y detalles sensibles; no exportar logs crudos a repo.

Diseña almacenamiento central con acceso de escritura acotado, lectura auditor y separación del actor que modifica infraestructura. Si atacante con rol admin puede deshabilitar trail/borrar destino, evidencia queda vulnerable. Configura alertas de cambio de logging y acceso a claves/roles, monitorea ingestión y delay. Integridad no equivale a autenticidad: hash chain por sí sola puede ser recalculada si se modifica todo; checkpoint externo confiable, timestamp/retención y controles de acceso refuerzan. Una ausencia de eventos no prueba ausencia de incidente si falta cobertura.

El programa audit crea sec/prev/event/hash con SHA256 de JSON de fixture; checkpoint de la punta guardado aparte en memoria. Mutación, reorden y truncado con checkpoint esperado no validan; reconstruir cadena distinta tampoco. No firma logs ni prueba servicio cloud. Para timeline correlaciona UTC, fuente, event ID/request ID, resource, cambio, actor de sesión, resultado y limitación. No imprimir credencial/metadata secret. El módulo 24 profundizará pipelines de monitoreo.

## Práctica y evidencia

- [Laboratorio 21: audit](laboratorios/21-audit.md) · [Código](codigo/audit.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R657, R658, R659 en el [catálogo de fuentes](../../docs/referencias.md).
