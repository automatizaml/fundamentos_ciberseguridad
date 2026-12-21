# 19. Propietarios, datos persistentes, migración y read-only rootfs

[Índice](README.md) · [Anterior](18-almacenamiento.md) · [Siguiente](20-contexto.md)

**Objetivo observable:** explicar el mecanismo y sus límites; cruza service, kind, source y mode con cuatro reglas de uso previstas.

En un contenedor que corre como 10001:10001, acceder a un volumen requiere permisos compatibles en el namespace y host. Si la VM usa userns-remap, UID interno 10001 podría mapear a un UID externo alto; si no usa mapeo distinto, puede coincidir con UID host. El nombre de usuario dentro del contenedor es una etiqueta de userspace; el kernel decide por IDs y contexto. Un UID numericamente igual no garantiza identidad de negocio. Un volumen inicializado por una versión de imagen puede contener archivos propiedad de un UID diferente; una nueva versión que cambia USER debe diseñar migración y retest.

Para una API read-only, imagina /app código y dependencias sólo lectura, /tmp tmpfs dimensionado, /var/lib/app volume propio según necesidad, /run/cred secreto read-only. Si el servidor intenta generar __pycache__ o almacenar archivos de sesión bajo /app, puede fallar. Modifica configuración de Python o ruta de estado en diseño, no relajes toda raíz; para Next.js comprueba generación de caché y necesidad real de escrituras en la edición concreta. Prueba inicio, carga y apagado, y el negativo de escritura de fixture fuera de estado. El runtime de scratch se usa para observar flags y UID, no para probar escritura.

Migrar volumen exige: respaldo consistente comprobado; versión destino y owner esperado; montajes y driver; cifrado y llaves; retest de aplicación, permisos y estado; control de concurrencia antes de cortar tráfico; plan de reversión incluyendo datos. No robes ownership de datos desconocidos con chown recursivo sin inventario. Tampoco asumas que restaurar un tar de DB en vivo es consistente. Verifica DB por herramienta nativa soportada, no por existencia de carpeta. El programa volumen modela actores/objetos, no monta.

## Consolidación práctica

Realiza el [laboratorio 14](laboratorios/14-volumen.md) con [código original](codigo/volumen.py). API con docs rw o bind de host se rechaza; worker sí escribe docs; no monta. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R534, R551, R552, en [referencias](../../docs/referencias.md).
