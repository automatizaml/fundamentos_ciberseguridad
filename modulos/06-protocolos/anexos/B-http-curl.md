# Anexo B — HTTP, curl y medición controlada

L = llamada al servidor propio de 06-G; D = ayuda local; O = observación. **Antes de cada L, inicia una instancia nueva de python3 -B codigo/http_local.py --manual y copia el puerto exacto impreso.** El servidor atiende una solicitud y termina. Define en shell POSIX `URL=http://127.0.0.1:PUERTO/health` con valor real impreso (no texto PUERTO); otras rutas son /ausente. En PowerShell define $URL y usa curl.exe. Todos ejemplos de curl con -q al principio (no carga configuración usuario), --noproxy '*' (solo local) y --max-time; no siguen redirecciones. No enviar credenciales, archivos ni datos reales. No efectuar HTTPS/h2/h3: la demo es HTTP/1.1 sin TLS, para protocolos cifrados únicamente ayuda en este módulo. Referencias R69–R74.


## curl: mensajes y campos de la demostración (L)

| Comando / expresión | Interpretación y límite |
|---|---|
| `curl -q --noproxy '*' --max-time 3 "$URL"` | GET, cuerpo |
| `curl -q --noproxy '*' --max-time 3 -sS "$URL"` | Sin progreso, muestra errores |
| `curl -q --noproxy '*' --max-time 3 -i "$URL"` | Headers y cuerpo |
| `curl -q --noproxy '*' --max-time 3 -I "$URL"` | HEAD sin cuerpo |
| `curl -q --noproxy '*' --max-time 3 -v "$URL"` | Verbose sobre datos ficticios |
| `curl -q --noproxy '*' --max-time 3 --http1.1 "$URL"` | Fuerza HTTP/1.1 |
| `curl -q --noproxy '*' --max-time 3 --request GET "$URL"` | GET explícito |
| `curl -q --noproxy '*' --max-time 3 --head "$URL"` | HEAD |
| `curl -q --noproxy '*' --max-time 3 --request POST -i "$URL"` | 405, método no permitido; sin carga |
| `curl -q --noproxy '*' --max-time 3 --header 'Accept: application/json' "$URL"` | Preferencia JSON |
| `curl -q --noproxy '*' --max-time 3 --header 'X-Demo: sad' "$URL"` | Header ficticio sin identidad |
| `curl -q --noproxy '*' --max-time 3 --user-agent 'SAD-LAB' "$URL"` | User-Agent demo |
| `curl -q --noproxy '*' --max-time 3 --connect-timeout 1 "$URL"` | Timeout de conexión |
| `curl -q --noproxy '*' --max-time 3 --dump-header - "$URL"` | Headers en stdout |
| `curl -q --noproxy '*' --max-time 3 --trace-ascii - "$URL"` | Wire en stdout solo fixture ficticia |
| `curl -q --noproxy '*' --max-time 3 --trace-time --trace-ascii - "$URL"` | Marcas de herramienta, no RTT |
| `curl -q --noproxy '*' --max-time 3 --include --silent --show-error "$URL"` | Headers, cuerpo y errores |
| `curl -q --noproxy '*' --max-time 3 --fail-with-body -X POST "$URL"` | Error curl y cuerpo 405, requiere versión compatible |
| `curl -q --noproxy '*' --max-time 3 --fail -X POST "$URL"` | Retorno curl de fallo ante 405 |
| `curl -q --noproxy '*' --max-time 3 --header 'Connection: close' "$URL"` | Petición cierre |
| `curl -q --noproxy '*' --max-time 3 --header 'Accept: text/plain' "$URL"` | Demo ignora negociación: sigue JSON |
| `curl -q --noproxy '*' --max-time 3 --header 'Cache-Control: no-cache' "$URL"` | Solicitud de revalidación, server no-store |
| `curl -q --noproxy '*' --max-time 3 --raw "$URL"` | No decodifica transfer encoding; demo content-length |
| `curl -q --noproxy '*' --max-time 3 --max-filesize 1024 "$URL"` | Restricción tamaño respuesta (semántica depende versión) |
| `curl -q --noproxy '*' --max-time 3 --proto '=http' "$URL"` | Limita esquema a HTTP en esta demo local |
| `curl -q --noproxy '*' --max-time 3 --ipv4 "$URL"` | Solo IPv4 |
| `curl -q --noproxy '*' --max-time 3 --no-progress-meter "$URL"` | Oculta barra, no errores |

## curl write-out (L, marcas habitualmente acumuladas en segundos)

| Comando / expresión | Interpretación y límite |
|---|---|
| `curl -q --noproxy '*' --max-time 3 -sS -w '\n%{http_code}\n' "$URL"` | Código HTTP |
| `curl -q --noproxy '*' --max-time 3 -sS -w '\n%{http_version}\n' "$URL"` | Versión negociada |
| `curl -q --noproxy '*' --max-time 3 -sS -w '\n%{time_namelookup}\n' "$URL"` | Tiempo acumulado DNS/lookup; URL IP no necesita DNS |
| `curl -q --noproxy '*' --max-time 3 -sS -w '\n%{time_connect}\n' "$URL"` | Tiempo acumulado a conexión |
| `curl -q --noproxy '*' --max-time 3 -sS -w '\n%{time_appconnect}\n' "$URL"` | TLS no aplica, generalmente 0 |
| `curl -q --noproxy '*' --max-time 3 -sS -w '\n%{time_starttransfer}\n' "$URL"` | Tiempo acumulado a primer byte |
| `curl -q --noproxy '*' --max-time 3 -sS -w '\n%{time_total}\n' "$URL"` | Total |
| `curl -q --noproxy '*' --max-time 3 -sS -w '\n%{size_download}\n' "$URL"` | Bytes de cuerpo transferido |
| `curl -q --noproxy '*' --max-time 3 -sS -w '\n%{size_header}\n' "$URL"` | Tamaño headers recibidos |
| `curl -q --noproxy '*' --max-time 3 -sS -w '\n%{size_request}\n' "$URL"` | Tamaño solicitud |
| `curl -q --noproxy '*' --max-time 3 -sS -w '\n%{speed_download}\n' "$URL"` | Promedio herramienta, no benchmark |
| `curl -q --noproxy '*' --max-time 3 -sS -w '\n%{remote_ip}:%{remote_port}\n' "$URL"` | Peer propio local |
| `curl -q --noproxy '*' --max-time 3 -sS -w '\n%{local_ip}:%{local_port}\n' "$URL"` | Extremo propio |
| `curl -q --noproxy '*' --max-time 3 -sS -w '\n%{content_type}\n' "$URL"` | Tipo contenido |
| `curl -q --noproxy '*' --max-time 3 -sS -w '\n%{num_connects}\n' "$URL"` | Nº conexiones nuevas del transfer |
| `curl -q --noproxy '*' --max-time 3 -sS -w '\n%{url_effective}\n' "$URL"` | URL efectiva local |
| `curl -q --noproxy '*' --max-time 3 -sS -o /dev/null -w 'code=%{http_code} connect=%{time_connect} first=%{time_starttransfer} total=%{time_total}\n' "$URL"` | POSIX descarta cuerpo; Windows NUL; no publicar métricas como rendimiento real |
| `curl -q --noproxy '*' --max-time 3 -sS -D - -o /dev/null "$URL"` | POSIX solo headers, GET; distinto de HEAD |
| `curl -q --noproxy '*' --max-time 3 -sS -o /dev/null -w '%{json}\n' "$URL"` | Metadatos estructurados en curl compatible, solo local |

## Ayuda, versiones y lectura (D)

| Comando / expresión | Interpretación y límite |
|---|---|
| `curl --version` | Protocolos y features compilados; no prueba soporte remoto |
| `curl --help` | Ayuda breve |
| `curl --help http` | Opciones HTTP |
| `curl --help tls` | Opciones TLS |
| `curl --help connection` | Opciones conexión |
| `curl --help timeout` | Opciones plazos |
| `curl --help verbose` | Trazas, cuidado con secretos |
| `curl --help all` | Catálogo local |
| `man curl` | Manual |
| `openssl version` | Versión OpenSSL, no negociación en red |
| `openssl s_client -help` | Documentar opciones client TLS, no conectar |
| `openssl x509 -help` | Documentación de certificados |
| `openssl verify -help` | Ayuda validación de cadena |
| `python3 -m pydoc http.client` | API cliente |
| `python3 -m pydoc http.server` | API server de práctica |
| `python3 -m pydoc ssl` | API TLS, módulo no ejecuta conexiones |
| `python3 -B codigo/http_local.py --help` | Ayuda del laboratorio |
| `python3 -B codigo/http_local.py` | L automática propia; no necesita iniciar manual |
| `python3 -B codigo/latencia.py` | O; cálculos sintéticos |
| `python3 -B -m unittest discover -s tests -v` | Pruebas locales y offline |

**Total: 66 ejemplos.**

No usar --insecure/-k ni deshabilitar validación TLS para resolver errores. No usar --retry para operaciones no idempotentes sin contrato ni tiempos acotados; la demo no necesita retry. Para HEAD usa -I, no solo -X HEAD (el manejo de cuerpo puede diferir). Los comandos de ayuda dependen de versión. Solo se verificó un subconjunto (registro de pruebas).