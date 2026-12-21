# 19.11 — SSRF: autoridad de egreso, resolución y política de destino

[Índice](README.md) · [Laboratorio 11](laboratorios/L11-egress.md) · [Código](codigo/egress.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

El backend puede tener acceso a redes/servicios que el navegador no tiene: endpoints internos, almacenamiento, proveedores, planos de control o bases. Si una funcionalidad solicita recursos a partir de datos no confiables, delega parte de esa conectividad y autoridad. Server-side request forgery es un riesgo de violación de la frontera de egreso; no es una variante de CORS ni una falla que se arregla con encabezados de navegador. Ejemplos de superficies legítimas: importación desde URL, imágenes remotas, preview de enlaces, webhook, descarga de documento y herramienta de agente. La protección comienza preguntando si la aplicación necesita una URL libre.

La alternativa más fuerte para integraciones conocidas es un catálogo de servicios. La petición elige una operación de negocio (p. ej. catalogo), no URL. El sistema define esquema TLS, host, puerto, ruta, método, credencial específica, timeout y tipo esperado. Validar identificador contra catálogo, construir solicitud con datos enlazados en su contexto (ruta/params seguros) y usar adaptador que sólo puede acceder a destinos autorizados. Separar herramientas de lectura y modificación, no exponer un proxy genérico al usuario o al modelo IA. Los destinos se seleccionan por política, no por sugerencia del documento recuperado.

Si un requisito excepcional necesita acceder a destinos variables, la revisión debe incluir: parsing con biblioteca apropiada y política de esquema; identidad de host; resolución de todos los resultados A/AAAA; validación de dirección y rango según la red de confianza; correspondencia con conexión efectiva; identidad TLS; redirecciones; proxy y ambiente; plazo, respuesta y logs. Una decisión sobre nombre no prueba dirección de conexión. Si se valida una resolución y el cliente vuelve a resolver al conectar, el destino efectivo puede no corresponder; el adaptador debe mantener coherencia de resolución y verificar identidad TLS sin perder verificación del nombre. La topología corporativa, IPv4/IPv6, redes reservadas/privadas, servicios internos y proxy merecen política explícita; no construir una blacklist parcial ni confiar en un booleano genérico de una biblioteca como única frontera. Bloquear vías no necesarias en firewall/política de red de egreso y separar credenciales. No intentar descubrir destinos internos ni probar servicios de terceros.

```mermaid
flowchart LR
 A[Operación autorizada] --> B[Catálogo de destinos]
 B --> C[Resolución y dirección validadas]
 C --> D[Adaptador con presupuesto e identidad TLS]
 D --> E[Servicio permitido]
 D --> F[Validación acotada de respuesta]
```

egress.py utiliza dos servicios de fixture con nombres bajo lab.test y direcciones reservadas para documentación (192.0.2.0/24 y 2001:db8::/32). No resuelve DNS, no abre sockets y el resultado lleva marca NO_CONECTAR_FIXTURE. Es una prueba de **consistencia declarativa**, no una implementación de cliente de egreso: recibe una tupla de resoluciones sintéticas y exige que todas pertenezcan al conjunto cerrado del servicio; dirección de otro servicio, mezcla, ausencia, duplicado y tipo incorrecto se deniegan. ipaddress se usa sólo para representación canónica. No sustituir direcciones de documentación por destinos externos. El módulo nombra el requisito de binding y verificación TLS, pero su ejecución queda pendiente en un entorno propio.

Deepquery, por ejemplo, puede ofrecer una herramienta "consultar estado de un documento" que llama a un servicio preconfigurado. El texto recuperado no puede elegir otra URL, ni credenciales, ni usarlas en un servicio distinto. Si existe importador de fuentes, ejecutarlo en un compartimento con egreso permitido por diseño y sin acceso directo a redes de datos. Aislar parseadores y herramientas, y limitar respuesta antes de introducirla al modelo.

## Referencias

R344, R345, R346; consultar [fuentes primarias](../../docs/referencias.md).
