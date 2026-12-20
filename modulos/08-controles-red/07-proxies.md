# 8.7 — Forward proxy, reverse proxy, TLS y límites de confianza

[Índice](README.md) · [Anterior](06-vpn.md) · [Siguiente](08-waf-limites.md)

**Objetivos:** explicar conexiones independientes, TLS termination/passthrough, identidad del cliente y enrutamiento por host/path; demostrar dos tramos locales con código.

Un forward proxy actúa en nombre de clientes que necesitan acceder a destinos autorizados. Puede limitar egress, observar metadatos y ofrecer caching; HTTPS a través de CONNECT puede quedar cifrado extremo a extremo entre cliente y destino, según diseño. No configurar un proxy abierto ni interceptar TLS ajeno. Reverse proxy representa servicios de backend, recibe solicitudes y decide destino según contrato. Un balanceador L4 selecciona por transporte/conexión; uno L7 puede usar Host, método, URI y otros campos según protocolo. Cada enfoque tiene diferentes visibilidades, costos y dependencias.

```mermaid
flowchart LR
 C[Cliente] -->|Conexión A / TLS| P[Reverse proxy]
 P -->|Conexión B / TLS si requerido| A[Backend]
 A -->|Conexión C| D[(DB)]
```

La IP origen de B suele ser del proxy, no del usuario. Handshake TCP/TLS exitoso en A no prueba salud de B. En termination, el proxy negocia TLS con cliente, descifra HTTP y puede iniciar TLS independiente con backend. Verifica nombre/cadena del backend cuando se use TLS; cifrar sin validar identidad no da la misma garantía. Passthrough mantiene tráfico cifrado hacia backend, limitando visibilidad de HTTP en proxy intermedio. mTLS autentica pares según PKI y configuración, no concede acceso a cualquier objeto. TLS y certificados se estudian en módulo 11.

## Cabeceras y autoridad

Host/authority provienen del protocolo, no certifican identidad de usuario. Un reverse proxy debe restringir hosts y rutas, elegir upstream fijo, no construir un destino arbitrario a partir del input. Nginx proxy_pass, proxy_set_header, proxy_ssl_verify y tiempos de espera tienen semántica precisa por versión, contexto y URI con/sin slash; no copiar un ejemplo sin revisar. Forwarded (RFC 7239) y X-Forwarded-For representan metadata propagada; pueden contener información aportada por clientes. No confiar en cabecera porque «parece IP interna». Configurar cada borde para limpiar/sobrescribir según topología de confianza y establecer quién puede conectar al backend.

| Solicitud | Peer conocido | Cabecera recibida | Decisión del modelo |
|---|---|---|---|
| A | 198.51.100.4 externo | 10.8.4.7 | Ignorar valor, cliente observado .4 |
| B | 10.8.1.10 proxy confiable | 198.51.100.4 | Aceptar IP única por contrato |
| C | 10.8.1.10 | cadena de varias IP | Denegar formato del modelo |
| D | 198.51.100.4 | — | Host distinto: 421 |

El modelo supone que el proxy previo se autentica/está protegido y sobrescribe un valor único. Una IP permitida como peer no demuestra autenticación robusta en toda red: restringir acceso, usar identidad de workload/canal según riesgo. No interpretar cadenas multihop con un split ingenuo; definir qué intermediarios son confiables y normalizar de manera consistente. El cliente reconstruido sirve como contexto de auditoría y límites, nunca identidad de tenant.

[proxy_politica.py](codigo/proxy_politica.py) toma campos ya separados y permite hosts exactos, GET/HEAD y solo dos rutas canónicas. Valida IP, rechaza cadena cuando espera IP única, limita path y devuelve backend simbólico con cabeceras regeneradas. No es parser HTTP íntegro, WAF, autenticación, validación TLS, normalizador general, ni proxy de producción. La política de rutas exactas es deliberadamente restrictiva; apps que usan queries/percent encoding requieren contrato explícito y coherente en todos los componentes. Los 400/421/404/405 son respuestas didácticas; en implementación real, 405 requiere cabecera Allow adecuada.

## Demostración local

[proxy_local.py](codigo/proxy_local.py) usa HTTPServer y HTTPConnection, dos servidores propios ligados a 127.0.0.1, puertos del SO. Backend responde GET /interno/salud con texto fijo si recibe la metadata creada por gateway. Gateway solo acepta Host portal.example.invalid y GET /salud, utiliza backend fijo local, **no** reenvía destino arbitrario ni la cabecera X-Forwarded-For del cliente. El Host es una cabecera manual: no se resuelve por DNS. Cada servidor procesa a lo sumo una solicitud, timeout acotado y cierre. Resultado 200 con backend-sintetico; otra ruta o host 404. En código, el backend confía solo de manera didáctica en un header que un proceso local podría enviar; no representa autenticación real.

Se observa un efecto concreto: aunque el cliente suministra un valor externo falso, gateway construye el suyo a partir del peer de socket, y backend devuelve el resultado previsto. No hay TLS, autenticación, concurrencia productiva, endurecimiento HTTP ni Internet. Jamás desplegar este código como proxy general. La prueba no instala Nginx.

## Errores y operaciones

502 suele representar respuesta upstream no válida según gateway; 504 es timeout de upstream según rol HTTP. No confundir éxito del proxy al aceptar conexión con éxito de operación. Un POST de firma que recibe 504 puede haber aplicado efecto; consultar estado e idempotencia antes de repetir. Timeout de conexión, de lectura y total tienen distintos significados; proxy_read_timeout en Nginx corresponde a intervalo entre sucesivas lecturas, no necesariamente duración total. Correlacionar los dos tramos sin registrar tokens ni cuerpo de documentos. 
**Prácticas:** [08-F](laboratorios/08F-proxy.md), [08-G](laboratorios/08G-proxy-local.md). **Fuentes:** R106–R108, R69.
