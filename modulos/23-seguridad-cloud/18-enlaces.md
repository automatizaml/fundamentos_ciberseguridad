# Lección 18 — Acceso temporal a objetos: URL prefirmada/SAS y delegación limitada

[Índice](README.md) · [Anterior](17-objetos.md) · [Siguiente](19-cifrado.md)

Una URL prefirmada o SAS delega acceso limitado a una operación/recurso según el servicio y mecanismo. Puede ser una bearer capability: quien obtiene el enlace puede usarlo durante la vigencia y condiciones, aunque no sea quien inició sesión en app; verificar exacto. No usar enlace como sustituto de autorización inicial. Emite después de autorizar tenant/objeto/versión/acción, TTL corto adecuado al uso y scope mínimo, evitando logs con URL completa. El enlace puede aparecer en historial, referrer, tickets o proxies; minimiza y utiliza HTTPS. Una expiración no borra copias descargadas ni revoca algo que ya ocurrió. Revocación anticipada depende de credenciales/policy/servicio; documenta.

Para descargar PDF firmado: app valida identidad, contrato y retiro de permiso, selecciona objeto/versionId y emite acceso temporal según política. No entregar URL para prefijo completo ni habilitar escritura si es descarga. Para upload, límites de tamaño/tipo y cuarentena, validación hash/bytes y autorización posterior antes de registrar documento; upload exitoso no significa documento válido. En AWS URLs prefirmadas dependen de credencial firmante y validez; Azure SAS tiene tipos, permisos, recursos y políticas; GCS signed URLs usan métodos y expiraciones de su API. No intercambiar formatos ni reutilizar un modelo local para firmar URLs cloud.

El laboratorio aplica HMAC-SHA256 real a JSON de tenant/object/operation/exp con clave efímera sólo memoria, compare_digest y bytes fijos; no genera URL ni usa SigV4/SAS/GCS. Al validar exp=120, ahora=119 válido; ahora=120 rechaza; distinto tenant/operación o modificación del mensaje invalida. El modelo no garantiza un solo uso ni revocación individual. Para descarga única necesitas estado de consumo atómico y controles de aplicación (módulo 20). No imprimir valores.

## Práctica y evidencia

- [Laboratorio 15: enlace](laboratorios/15-enlace.md) · [Código](codigo/enlace.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R640, R641, R642 en el [catálogo de fuentes](../../docs/referencias.md).
