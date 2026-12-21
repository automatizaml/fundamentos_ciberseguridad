# 31. UFW, nftables, conntrack y políticas IPv4/IPv6

[Índice](README.md) · [Anterior](30-red.md) · [Siguiente](32-apparmor.md)

### Qué decide un firewall Linux

Netfilter infraestructura kernel implementa hooks en rutas de paquetes; nftables herramienta para reglas de tablas/cadenas/sets, UFW frontend simplificado según distribución. INPUT para tráfico al host, OUTPUT originado, FORWARD reenviado según ruta y configuración; NAT y filter no equivalen. Conntrack registra estados (NEW, ESTABLISHED, RELATED, etc.) según flujo; una regla que permite ESTABLISHED no significa toda respuesta segura de aplicación ni autoriza nuevos accesos. Orden de hooks/cadenas/priority y políticas, interfaces, direcciones, puertos/estado importa. No mezclar UFW/nftables/iptables manuales sin entender backend/reglas gestionadas por Docker/VPN. Reglas de proveedor no garantizan bloqueo local ni viceversa, y IPv6 requiere evaluación.

### Diseño antes de aplicar

Construir matriz de flujo por origen/destino/servicio y justificación, default deny donde apropiado, excepciones de gestión y healthcheck, respuestas, egress a dependencias autorizadas. DNS/NTP, TLS, actualizaciones, copias, correo, VPN tienen necesidades propias; no copiar allow all ni deny all remoto. Para cada regla, documentar responsable, plazo, prueba positiva y negativa, contexto real y persistencia tras reboot. En staging con VM/consola, validar antes de aplicar, plan revertir configuración previa, considerar firewall del proveedor y rutas. No deshabilitar firewall para diagnosticar; revisar contadores/logs mínimos, socket local y flujo de aplicación. No hacer cambios vía única sesión remota sin recuperación. No se incluye ruleset desplegable ni se ejecuta nft/ufw (ausentes en entorno).

Modelo red se usa para demostrar default deny de tuplas ficticias. No mide si paquete llega ni configuración de kernel. En staging autorizado, usar comandos read-only de estado y consulta acotada, comprobar acceso legítimo por camino permitido y rechazo bajo suite de propia VM (no redes ajenas), conservar evidencia sin IP/clientes reales. No ejecutar escáneres ni modificar firewall desde este repo. Módulos 8 y 22 profundizan VPN/contenerización.

**Pregunta:** DB escuchando en 127.0.0.1 y firewall deny externo, ¿ya evita acceso de app comprometida? No. Identidad DB/roles y aislamiento local complementan.

## Práctica y comprobación

Realiza el [laboratorio 27](laboratorios/27-red_modelo.md) con [código original](codigo/red_modelo.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R488, R489, R490 en [referencias](../../docs/referencias.md).
