# 11. Proxies inversos, balanceadores y rutas de aplicación

## Objetivos

Vincular endpoint lógico, Host/SNI, puerto de entrada, ruta y backend; inventariar exposición de servicios sin tratar HTTP como puerto único; detectar inconsistencias documentales.

## 1. Un puerto, muchos servicios

En arquitectura SaaS, un reverse proxy recibe conexiones y selecciona virtual host y ubicación. En TLS, SNI puede determinar contexto de certificado; en HTTP Host o :authority y reglas lógicas intervienen en seleccionar ruta. Un mismo socket 443 sirve varios nombres y apps; un backend puede carecer de puerto publicado. Exposición lógica requiere inventario de rutas, protocolo, método, dueño, clase de datos y control. Un balanceador L4 distribuye conexiones; L7 puede terminar TLS/HTTP y aplicar reglas específicas, con dependencias y auth. No confundir.

La documentación Nginx explica selección de server y location; comportamiento efectivo depende de listen, server_name, default server, prefijos, regex, reescrituras, includes, variables y versión. El modelo de este curso no implementa selección de Nginx. No prueba rutas no documentadas, virtual hosts ocultos, ni endpoints externos. Se analiza inventario declarado de aplicaciones propias.

| Nombre ficticio | Ruta declarada | Método | Servicio | Zona esperada | Control |
|---|---|---|---|---|---|
| portal.lab.test | /estado | GET | api | pública-sim | autenticación app |
| portal.lab.test | /gestion | GET | admin | gestión | autenticación reforzada |
| portal.lab.test | /firma | POST | firma | cliente autenticado (diseño) | autorización recurso y consentimiento |

Las rutas son ficticias. No se conectan servicios reales. Una ruta de gestión no debe depender solo de que la UI o el proxy oculte enlace; política de red y autorización efectiva de backend importan. Declaración de autenticación no prueba implementación. El módulo 20 abordará autorización de API. En aplicaciones de RAG, la ruta de consulta puede estar expuesta legítimamente y aun requerir aislamiento de fuentes y tenant en backend.

## 2. Revisión declarativa

[proxy.py](codigo/proxy.py) valida nombres .test con esquema restringido, clave host/prefijo/método, IDs únicos, existencia de servicio referenciado. Para zona gestión exige autenticación declarada, y reporta falta como observación de diseño. Se prohíben en perfil rutas con .., %, métodos distintos de GET/POST porque no se implementa normalización HTTP completa. No significa que tales caracteres/métodos sean siempre vulnerables. No es parser de Nginx ni validador de cumplimiento. Relación de grupos de rutas debe incluir revisión del default, familia, método y backend real; no deducir del modelo.

Si registro de ruta refiere servicio no inventariado, resultado es inconsistencia; puede ser simplemente falta de metadata. No ampliar scope intentando localizar servicio. Dos rutas exactas duplicadas requieren reconciliar origen, build y prioridad. Prefijos superpuestos pueden ser legítimos y no se resuelven por este modelo. Registrar explícitamente precedencia efectiva en una evaluación autorizada.

## 3. Contrato por salto

Cliente → proxy: protocolo/TLS, identidad de servicio, política de origen, disponibilidad. Proxy → aplicación: destino lógico y red, auth de servicio si corresponde, cifrado y política de headers de confianza. App → BD: identidad de servicio, tenant/recurso, transacción. Una terminación TLS no certifica cifrado de todos los enlaces. Un proxy puede cambiar cabeceras, pero el backend no debe confiar en valores de identidad provenientes de cliente no autenticado. Diseñar fronteras y verificar cada salto por separado (módulo 11 TLS/mTLS).

Un puerto de backend en loopback de la red host puede estar disponible por proxy, y eso puede ser diseño correcto. Una aplicación que se mueve a contenedor puede cambiar el significado de loopback. El inventario necesita namespace y dependencia. Si hay múltiples balanceadores/revisiones con caché, pruebas de un endpoint no identifican todos. Conservar configuración efectiva y fecha.

## 4. Evidencia y mantenimiento

No usar salida de configuración completa que podría contener rutas internas, certificados privados, upstream o datos sensibles en repositorio. Los catálogos referencian documentación y consultas mínimas de laboratorio propio. Construir exportación por campos: nombre lógico, ruta aprobada, servicio ID, revisión, condición de autenticación, expiración de excepción y fuente; no almacenar tokens/cuerpos. Un cambio de ruta requiere revisión de dependencias y regresión en el propio entorno autorizado.

**Práctica:** [Laboratorio J](laboratorios/J-proxy.md). Evalúa rutas estáticas, servicio faltante y autenticación no declarada; redacta hallazgo de diseño sin afirmar acceso indebido. **Fuentes:** R221, R194–R195. [Siguiente](12-certificados.md).
