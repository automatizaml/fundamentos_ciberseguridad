# 47. Caso Odoo multicompañía: servicios Linux, datos, proxy y backup

[Índice](README.md) · [Anterior](46-deepquery.md) · [Siguiente](48-incident.md)

Odoo suele ejecutar aplicación Python, Postgres, proxy y almacenamiento de adjuntos; con workers adicionales y websocket/long polling según versión y configuración. Roles de Linux y roles Postgres son distintos. No hagas que el usuario Linux de Odoo obtenga privilegios de administración del sistema ni que el rol de DB tenga superusuario por comodidad; revisa las necesidades reales de creación y migración por separado. El aislamiento multicompañía requiere autorización de aplicación y, cuando proceda, controles de DB adicionales, no solo un usuario Unix dedicado.

El usuario de runtime necesita leer módulos instalados y escribir únicamente el filestore o directorios de estado que corresponden. El desarrollo de addons se despliega mediante un mecanismo controlado; no dejes al servicio con escritura general sobre ejecutables que luego carga. Una configuración de proxy requiere upstream, cabeceras de confianza y tamaño/timeout acordes al caso; no publiques interfaces de operación ni acceso directo a Postgres. Comprueba rutas de acceso y autenticación con la versión exacta (referencias del módulo 17 y 18).

La prueba de restauración de un sistema con 6 empresas debe cubrir: identificación del respaldo y punto temporal, DB más filestore consistente, cuentas y ACL por empresa, adjuntos y facturas ficticias, cron y colas, protección frente a reenvío de email o integración externa en el clon, reconciliación de registros críticos y saneamiento de credenciales. Una réplica de producción para pruebas debe estar autorizada y minimizar datos. Para probar hardening utiliza un conjunto sintético, no la base real de Indoor o Barca. El laboratorio tar enseña restauración cerrada; no sustituye un respaldo PostgreSQL/Odoo.

## Práctica y comprobación

Realiza el [laboratorio 35](laboratorios/35-respaldo.md) con [código original](codigo/respaldo.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R459, R462, R508 en [referencias](../../docs/referencias.md).
