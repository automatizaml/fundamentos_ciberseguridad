# 15. Bridge Docker, veth, DNS, redes Compose y conectividad

[Índice](README.md) · [Anterior](14-daemon-rootless.md) · [Siguiente](16-publicacion.md)

**Objetivo observable:** explicar el mecanismo y sus límites; distingue intersección de redes y autorización de la tupla origen, destino, puerto.

Una red bridge Linux conecta interfaces tipo veth y un bridge que participa en forwarding local. El contenedor suele tener interfaz en un namespace y su peer en el host. En redes de usuario de Docker, existe resolución de nombres de servicio mediante DNS incorporado según configuración, dirección IP puede cambiar tras recreación. Usar nombre de servicio para la dependencia en Compose evita acoplar a IP. Un único bridge compartido con todos los servicios les da potencial de conectividad entre pares de esa red; no garantiza que sólo el cliente previsto podrá usar un puerto.

~~~text
front: proxy ---- api
datos:            api ---- db
jobs:             api ---- worker
indices:                  worker ---- vector
~~~

En la matriz de aula proxy→api 8080, api→db 5432, api→worker 9000 y worker→vector 6333 son necesidades explícitas. db y api comparten datos, por lo que hay reach(db,api) aunque la matriz de aplicación no requiera iniciar flujo inverso hacia API. El modelo no crea reglas direccionales; muestra por qué pertenencia de red y autorización de flujo no son lo mismo. Un servicio multi-homed puede unir dominios de confianza mediante aplicación; no debe reenviar tráfico arbitrariamente. El control de egress/ingress y autenticación aplica por separado.

Las redes internal de Compose restringen conectividad externa de esa red, pero un servicio conectado además a una red con salida podría tener otras rutas. Un nombre resuelto no prueba que el servicio esté listo ni que tenga TLS/autenticación. En staging contrasta salud, binding, red y rutas con datos de fixture. Nunca pruebes redes ajenas. Para Odoo/DB e índice RAG, restringe publicación y redes compartidas a dependencias necesarias.

## Consolidación práctica

Realiza el [laboratorio 11](laboratorios/11-red.md) con [código original](codigo/red.py). db->api comparte red, no es flujo requerido; matriz de 100 subcasos no constituye filtrado real. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R545, R546, R547, en [referencias](../../docs/referencias.md).
