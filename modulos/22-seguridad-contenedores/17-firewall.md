# 17. Docker, firewall host, iptables/nftables y egress

[Índice](README.md) · [Anterior](16-publicacion.md) · [Siguiente](18-almacenamiento.md)

**Objetivo observable:** explicar el mecanismo y sus límites; tupla exacta servicio, destino simbólico y puerto.

Docker configura componentes de filtrado y forwarding conforme a backend y versión, especialmente redes bridge y puertos publicados. Una regla de firewall que afecta INPUT no cubre necesariamente paquetes DNAT/forwarded a un contenedor. En backend iptables, DOCKER-USER ha sido el punto documentado para reglas propias anteriores a determinadas cadenas de Docker; para backend nftables la arquitectura/precedencia difiere, y la integración depende de la versión. No borres cadenas creadas por Engine ni cambies el backend sin migración autorizada. No presumas que UFW protege automáticamente puertos publicados: contrasta el trayecto completo y política de proveedor; revisa documentación de la edición instalada.

~~~text
red externa -> firewall proveedor -> interfaz host
   -> routing/DNAT/forward -> bridge -> contenedor
                         ^ controles host según backend
~~~

Para salida, una API con acceso a proveedor LLM o correo transaccional necesita destino autorizado, TLS, presupuesto y una política de aplicación contra SSRF (módulo 19). Docker bridge no implementa por sí solo una whitelist semántica por FQDN. Resolvedores, redirects, IPv6 y proxies requieren diseño; no habilites salida ilimitada a todos los contenedores para resolver un fallo de DNS. El modelo egreso.py permite dos tuplas simbólicas de identidad-destino-puerto y deniega otras; no resuelve nombres ni crea reglas. El registro de DNS/egress debe minimizar datos. En staging verifica flujo hacia servicio ficticio en propia VM y rechazo de flujo no necesario, sin Internet ni evasión de redes corporativas.

Prueba de ruta: si DB no debe publicarse, verifica que no haya ports, verifica que sólo redes requeridas estén conectadas y control efectivo. Revisa v4/v6, proxy y cloud ACL. No probes producción sin alcance. Si el cambio al firewall afecta administración, opera con consola de emergencia y rollback definidos en módulo 21. Una lista de puertos correctos no valida la política si rutas directas o controles de otro host difieren.

## Consolidación práctica

Realiza el [laboratorio 13](laboratorios/13-egreso.md) con [código original](codigo/egreso.py). DB no tiene salida al proveedor; otro puerto/actor no está autorizado. No resuelve DNS. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R548, R549, R550, en [referencias](../../docs/referencias.md).
