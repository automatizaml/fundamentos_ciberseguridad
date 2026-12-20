# 6.8 — HTTP: mensajes, semántica, caché y APIs

[Índice](README.md) · [Anterior](07-dhcp.md) · [Siguiente](09-http-avanzado-tls.md)

**Objetivos:** leer una solicitud/respuesta, separar método, representación, framing y semántica; diseñar diagnósticos de API precisos y reconocer los límites de la capa de transporte.

## 1. Qué es HTTP realmente

El protocolo HTTP define un intercambio de mensajes entre clientes, intermediarios y servidores sobre recursos identificados por URI. Es stateless en semántica: cada solicitud debe contener el contexto necesario para su comprensión, sin depender de un orden implícito de solicitudes anteriores según el protocolo. Aplicaciones pueden mantener sesiones (cookies, tokens, estado servidor), el transporte puede reutilizar conexiones y HTTP/2-3 multiplexan streams. No confundir "sin estado" con "sin autenticación" o "sin conexiones". HTTP/1.1, HTTP/2 y HTTP/3 comparten semántica, cambian formatos/framing y transporte. HTTPS es HTTP protegido en tránsito por TLS (en HTTP/3 TLS integrado a QUIC).

URI ejemplo documental: https://portal.sad.example:443/api/documentos?estado=pendiente#detalle. Scheme https; autoridad host y puerto; path /api/documentos; query estado=pendiente; fragment detalle normalmente procesado localmente, no se envía como request-target HTTP ordinario. Los parámetros son datos potencialmente sensibles: no incluir contraseña, tokens o identificadores privados en URL/logs. Origin web suele definirse por scheme, host, puerto; diferente a host físico o IP; CORS y políticas de navegador se estudian después. Caracteres codificados en porcentaje representan bytes, no autorización; normalizar y validar según reglas coherentes entre proxy y aplicación.

## 2. HTTP/1.1 en el wire

Solicitud sintética de 06-I (CRLF reales, línea vacía al final):
```http
GET /health HTTP/1.1
Host: portal.sad.example
Connection: close

```
Request line = method SP request-target SP version CRLF. Header field-lines contienen nombre: valor + CRLF; línea vacía CRLF delimita encabezados, luego cuerpo si lo determina framing. Host selecciona autoridad en HTTP/1.1. Una solicitud al origin usa normalmente origin-form (path y query), proxys pueden requerir otras formas. Los nombres de campos HTTP no distinguen mayúsculas/minúsculas, valores dependen del campo. Las representaciones de texto mostradas no sustituyen bytes CRLF al serializar. 

Respuesta fixture:
```http
HTTP/1.1 200 OK
Content-Length: 2
Content-Type: text/plain
Connection: close

OK
```

Status line version SP status-code SP reason-phrase (opcional en términos semánticos); encabezados y cuerpo. Content-Length de 2 expresa octetos del contenido, no caracteres, número de campos ni total de TCP. El cuerpo aquí "OK" de dos bytes, sin salto final. Connection: close indica cierre tras intercambio, útil en demo; HTTP/1.1 admite conexiones persistentes por defecto con delimitación correcta. El método HEAD devuelve encabezados que corresponderían a GET, **sin cuerpo**; puede declarar Content-Length representativo. Los códigos 1xx, 204 y 304 tienen reglas específicas de no contenido; respuesta CONNECT 2xx cambia a túnel. 

### Delimitación de mensaje: por qué no basta recv(4096)
TCP no ofrece fronteras; puede entregar mitad de una línea o dos solicitudes juntas. Para interpretar HTTP/1.1, servidor aplica reglas de framing de RFC9112 según método, estado, Transfer-Encoding, Content-Length y tipo de respuesta. Transfer-Encoding: chunked usa tamaños hexadecimal, datos, CRLF, chunk de tamaño cero y sección de trailer opcional; no equivale a Content-Encoding gzip (compresión de representación). Content-Length debe reflejar los octetos enviados de contenido; valores inválidos, conflictos y framing ambiguo requieren tratamiento seguro según norma e implementación. Proxy y backend deben ser coherentes; rechazar ambigüedades en lugar de construir parser ad hoc. Este módulo usa stdlib para mensajes válidos de práctica, no prueba solicitudes ambiguas/adversarias. Los módulos de seguridad de app profundizarán en controles.

## 3. Métodos: safe, idempotente y efectos de negocio

| Método | Intención semántica | Seguro* | Idempotente* |
|---|---|---|---|
| GET | Obtener representación | Sí | Sí |
| HEAD | Encabezados como GET, sin cuerpo | Sí | Sí |
| OPTIONS | Opciones de comunicación | Sí | Sí |
| POST | Procesar representación según recurso | No | No en general |
| PUT | Crear/reemplazar representación objetivo | No | Sí |
| DELETE | Solicitar eliminación de asociación recurso | No | Sí |
| PATCH | Modificación parcial | No | No en general |
| CONNECT | Establecer túnel | No | No |
| TRACE | Diagnóstico loop-back de mensajes (conceptual) | Sí | Sí |

*Seguro significa semántica prevista de solo lectura, no ausencia universal de efectos secundarios (p. ej. logs) ni seguridad frente a ataques. Idempotente significa efecto pretendido de repetición igual a una vez; respuestas pueden diferir (DELETE 204, después 404), y aplicación debe cumplir contrato. POST de firma/pago no se reintenta a ciegas cuando expira conexión: servidor podría haber persistido la acción, aun si cliente no recibió respuesta. Definir clave de idempotencia vinculada a sujeto, operación y parámetros, almacenamiento transaccional, expiración y política de replay; no confiar únicamente en método o número de TCP. El diseño específico se trabaja más adelante. No usar GET para operaciones que modifican negocio.

## 4. Status codes: interpretación y próximo paso

| Código | Significado típico | Investigación |
|---|---|---|
| 100 Continue | Sugerencia de seguir enviando carga | Flujo upload y expectativas |
| 200 OK | Operación procesada según semántica | Validar payload, contrato y resultado |
| 201 Created | Nuevo recurso | Location/identificador y persistencia |
| 202 Accepted | Aceptada, no necesariamente finalizada | Estado job/seguimiento |
| 204 No Content | Éxito sin contenido | No intentar parsear JSON vacío |
| 301 / 308 | Movimiento permanente | Location; 308 preserva método |
| 302 / 307 | Redirección temporal | 307 preserva método; cliente 302 puede cambiar POST a GET |
| 303 See Other | Consultar otro recurso (usual GET/HEAD) | Flujo post-redirección |
| 304 Not Modified | Revalidación caché | Usar representación almacenada |
| 400 Bad Request | Solicitud inválida | Formato/framing/validación |
| 401 Unauthorized | Credenciales faltantes/incorrectas (challenge pertinente) | Autenticación |
| 403 Forbidden | Entendió pero rehúsa | Política/autorización |
| 404 Not Found | No encontrado o no divulgado | Ruta, recurso, autorización |
| 405 Method Not Allowed | Método conocido no permitido para recurso | Allow |
| 409 Conflict | Conflicto con estado actual | Versiones, transacción |
| 412 Precondition Failed | Precondición falla | If-Match / versión |
| 413 Content Too Large | Carga excede límites | Límites cliente/proxy/app |
| 415 Unsupported Media Type | Tipo no soportado | Content-Type y formato |
| 422 Unprocessable Content | Semánticamente no procesable | Validación de datos |
| 429 Too Many Requests | Límite de tasa | Retry-After si presente, política de backoff |
| 500 Internal Server Error | Fallo en servidor | Correlación/logs sin datos sensibles |
| 502 Bad Gateway | Gateway recibe respuesta upstream inválida | Proxy y upstream; implementación puede usarlo para fallo de conexión |
| 503 Service Unavailable | Servicio temporalmente indisponible | Readiness, mantenimiento, capacidad |
| 504 Gateway Timeout | Gateway espera upstream sin respuesta a tiempo | Tiempo de upstream, dependencia, presupuestos |

HTTP 200 no prueba que un dato sea auténtico ni que negocio haya tenido éxito si contrato de API codifica error en cuerpo. HTTP 401 y 403 no son códigos de TCP; recibirlos implica que al menos hubo respuesta HTTP en algún extremo. Un código de gateway puede producirlo proxy anterior a aplicación. Ver headers/log correlacionado y origen real. 
HTTP no garantiza que se use REST; REST distingue recursos, representaciones y restricciones arquitectónicas. JSON es formato de representación no método de transporte. Content-Type indica media type, Accept preferencias; validar contenido y tamaños. Un TLS correcto protege canal, no comprueba coherencia de JSON.

## 5. Caché HTTP, validación y privacidad

Caché privado (navegador) o compartido (proxy/CDN) puede reutilizar respuesta según método, código, directivas, clave y reglas. Cache-Control: max-age=300 establece frescura relativa; no-cache significa no reutilizar sin revalidar (no es simplemente "no almacenar"); no-store ordena no almacenar en caché bajo condiciones normativas, no es promesa de borrado de logs o memoria. private limita uso por cachés compartidos. ETag identifica versión de representación para peticiones condicionales; If-None-Match → 304 si no cambió según comparación; If-Match permite evitar sobrescrituras cuando versión no coincide (412). Last-Modified / If-Modified-Since alternativa temporal con su precisión/límites. Vary indica qué campos de solicitud influyen en representación (Accept-Encoding etc.); caché ignora/mezcla contexto indebidamente si política no está bien configurada. No cachear respuestas tenant-específicas o con datos de RRHH en compartida sin diseño y validación rigurosos. Vary no sustituye control de acceso.

## 6. Cookies y sesiones (introducción)

HTTP sesión puede usar cookies Set-Cookie enviadas por servidor y Cookie por cliente bajo alcance de dominio/path, atributos Secure (canal seguro), HttpOnly (limitación acceso desde JS), SameSite (política cross-site). Ninguno reemplaza autorización ni elimina CSRF/XSS en todos casos. Tokens bearer requieren canal seguro, expiración, scopes/audiencia y almacenamiento seguro; un identificador no debe viajar en URL. No usar credenciales reales en laboratorio. 
En una API multiempresa: autenticación identifica sujeto, autorización decide si sujeto puede leer ese documento y tenant; confirmación de TLS no responde a ambas. El RLS de base de datos añade defensa, no sustituye validación de solicitudes.

**Práctica:** [06-G](laboratorios/06G-http.md); [06-I](laboratorios/06I-pcap.md). **Fuentes:** R69–R71.
