# Lección 44 — Migración de VPS y plan de salida: portabilidad y lock-in

[Índice](README.md) · [Anterior](43-odoo.md) · [Siguiente](45-iac-taller.md)

Lock-in no es solamente formato de datos: IAM, KMS, object APIs, backup, DNS, snapshots, logs, redes y runbooks pueden depender de proveedor. Diseña interfaz y formatos exportables cuando conveniente, documentación actualizada, llaves y credenciales recuperables, y pruebas periódicas. Un servicio gestionado puede reducir carga operativa aunque aumente dependencia; evalúa riesgo, esfuerzo, costo operativo y posibilidad de migrar. No prometer que Docker Compose lleva toda infraestructura de una nube a otra: sólo artefactos y config compatibles, datos/red/identidades requieren reconciliar.

Secuencia conceptual: inventario y dependencia/owner; elegir zona y política de datos; medir RPO/RTO; preparar entorno destino y baseline antes de mover; generar copia consistente; restaurarla y validar ACL/negativos; reducir TTL cuando permitido por plan; definir ventana sin doble escrituras o mecanismo de replicación; cortar ruta sólo con aprobación y health; monitorear y retest; mantener origen recuperable por ventana, luego retirar según retención/contrato. No borrar DNS, VM, backups o claves antes de prueba; no automatizar cambios real en curso. Si el destino cambia arquitectura amd64/arm64, verificar manifest digest de plataforma y compatibilidad de extensiones/DB.

Ejemplo: traslado de RAG incluye docs, ACL metadata, índice o reconstrucción, versión embedding y parámetros, LLM credenciales y ruta; Firmatraza eventos y firmas; Odoo DB+filestore+addons. Snapshot no necesariamente portable entre proveedores. Evita backup en la misma cuenta que se va a cerrar. El modelo drift compara estado esperado/observado y destaca extra, missing, changed; agrega revisión de identidad, región y recursos críticos.

## Práctica y evidencia

- [Laboratorio 25: drift](laboratorios/25-drift.md) · [Código](codigo/drift.py)
- [Laboratorio 30: presupuesto](laboratorios/30-presupuesto.md) · [Código](codigo/presupuesto.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R599, R680, R691 en el [catálogo de fuentes](../../docs/referencias.md).
