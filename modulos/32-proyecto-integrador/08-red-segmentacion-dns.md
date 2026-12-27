# 08 · Redes, direccionamiento y segmentación

La red local del proyecto usa un socket 127.0.0.1 efímero para TLS real. En Compose, el edge conecta red privada y edge, API sólo privada; DB opcional en privada, puerto host de bootstrap limitado a 127.0.0.1:55432, Prometheus privado. Una red Docker marcada interna restringe conectividad externa por esa red, pero no reemplaza firewall host, control de DNS/egress, configuración del daemon ni verificación de rutas; el proxy en dos redes es punto de tránsito.

Esta topología reduce superficie, no prueba que el host no pueda llegar a API/DB. La exposición efectiva depende de bind, publicación de puertos, namespace, NAT y reglas de Docker/OS/cloud. Validar cada capa. Usar nombres de servicio api, db para resolución interna; nunca confiar tenant por subdominio enviado por el cliente.

Si el servicio migra a cloud: DNS público apunta sólo edge, endpoints administrativos en canal VPN/allowlist, DB en red privada con autenticación y cifrado apropiado. La política de egress debe permitir sólo dependencias necesarias; el RAG del aula no hace llamadas externas. Para proveedor externo futuro, registrar destino, datos enviados y tiempos, limitar mediante políticas efectivas. No permitir URLs arbitrarias del usuario en herramientas.

Diagrama de conectividad: cliente -> TLS edge -> HTTP API de red aislada; API -> DB; monitor -> API /metrics; sin ruta pública a DB ni métricas. Probar en staging los puertos permitidos, denegados, resolución y recuperación si DNS falla.
