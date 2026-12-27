# 05 · Arquitecturas local, staging y producción

La arquitectura local permite comprender y depurar en un proceso controlado. SQLite realiza transacciones y backup reales, y AES-GCM se ejecuta con biblioteca de criptografía; FastAPI despacha solicitudes reales ASGI y una prueba ejecuta HTTPS en socket loopback. No necesita Docker ni PostgreSQL para aprender.

La configuración de staging propone un edge Nginx en 127.0.0.1:8443, API sin puerto de host, red interna, Prometheus opcional sin puerto público; existe un override PostgreSQL 17 con esquema/roles/políticas y adaptador. La prueba de parser YAML no inicia servicios ni valida configuración renderizada. En este entorno no se dispone de daemon Docker, Nginx ni motor PostgreSQL, por lo que son candidatos explícitamente no ejecutados.

Producción requiere un diseño distinto: DNS/TLS públicos con renovación, firewall y acceso administrativo restringido, base durable con cuentas separadas, KMS, backups en dominio de falla distinto, monitoreo externo, IdP, seguridad de frontend, colas, control de egress y pruebas operativas. No cambiar bind a 0.0.0.0 para convertir el aula en producción.

## Tres puertas de avance

1. Local: regresión, demo, negativos, TLS y recuperación.
2. Staging: entorno autorizado aislado, versiones fijadas, build, pruebas nativas y de integración, recursos observados, retest.
3. Producción: legal y seguridad, capacidad, acuerdos, propietarios, backup/restore, rollback, acceso operativo, aprobación humana y monitoreo.

Aún un staging correcto no prueba un sistema real: diferencias de red, datos, roles, proveedor y carga pueden alterar comportamiento. [Guía de despliegue](anexos/J-despliegue.md).
