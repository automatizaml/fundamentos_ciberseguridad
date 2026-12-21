# Lección 46 — Expediente final: arquitectura, IAM, red, secretos, DR y gate

[Índice](README.md) · [Anterior](45-iac-taller.md)

Proyecto integrador: diseña un SaaS con VPS/servicios gestionados ficticios. Define requisitos de datos, BIA, RPO/RTO, SLO, responsabilidades; inventario y región/domains, administración/identidades, flujos privados, TLS y storage; policy de secrets y KMS, backups/versiones, logging y alertas, IaC y control de cambios. Define cada control crítico con positivo (lo legítimo funciona) y negativo (fuera de contrato no autorizado), herramientas/versiones y evidencia mínima sin secretos. Elige VPS sencillo o arquitectura multi-zone según justificación; documenta compensatorios. No conectar redes ni recursos.

~~~text
diseño -> pruebas locales ->
   staging autorizado -> revisión de propietario -> decisión
~~~

Integrador ejecuta 31 comprobaciones locales (algunas mecanismos reales y otras modelos); marca 26 pendientes de pruebas cloud/IaC y operación, total 57. Gate PENDIENTE. El modelo no prueba IAM, STS, API, KMS, storage, red, private endpoint, metadata, VPN, Terraform, logs cloud, residencia, cost, DR o failover reales. Prueba AESGCM y HMAC/Ed25519 son locales, no identidad/servicio de proveedor; SQLite restore local no acredita DR PostgreSQL. No calcular porcentaje de "seguridad" como 31/57; es cobertura de condiciones de aula, no valoración integral. Una sola ausencia de restore/consola o control de exposición puede bloquear release. Los anexos contienen criterios de staging y limitaciones, no acciones automáticas.

Entregable: diagrama, ficha de responsabilidades, matriz de roles/flows, presupuesto, clasificación, evidencia de pruebas, plan de cambio, ruta de recuperación y riesgos remanentes; owner y plazo de cada control pendiente. Revisa privacidad: ninguna credencial, datos de cliente o endpoint real. Próxima unidad 24: monitoreo, logs, detección y sincronización, con correlación y alertas técnicas.

## Práctica y evidencia

- [Laboratorio 32: gate](laboratorios/32-gate.md) · [Código](codigo/gate.py)
- [Laboratorio 22: postura](laboratorios/22-postura.md) · [Código](codigo/postura.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R599, R601, R602 en el [catálogo de fuentes](../../docs/referencias.md).
