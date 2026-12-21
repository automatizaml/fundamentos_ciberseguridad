# Anexo C — Herramientas y plataforma: 54 referencias no ejecutadas

[Índice](../README.md)

Comandos de consulta en copias **propias de aula**. No son parte del conteo de los anexos A/B y no se verificaron en esta sesión. La disponibilidad y las opciones cambian con versión, distribución, shell y plataforma. No requieren efectuar solicitudes a destinos, ejecutar escáneres, levantar servicios ni modificar configuración. No compartir salidas que revelen rutas sensibles, inventario privado o variables. Para consultar un proyecto Node se requiere su copia local; para Docker, Nginx, OpenSSL, ClamAV y PDFsig que las herramientas ya estén disponibles. No instalar por este anexo.

| N.º | Plataforma | Comando de referencia | Interpretación |
|---:|---|---|---|
| 1 | Python | `python3 --version` | Versión del intérprete; contrastar con registro. |
| 2 | Python | `python3 -m pip --version` | Versión de pip y entorno; no instala. |
| 3 | Python | `python3 -m pip list` | Inventario del entorno desechable; no confundir con SBOM. |
| 4 | Python | `python3 -m pip check` | Compatibilidad declarada entre dependencias; no detecta vulnerabilidades. |
| 5 | Python | `python3 -m pip show fastapi` | Distribución y versión; no leer entornos ajenos. |
| 6 | Python | `python3 -m pip show starlette` | Versión del framework ASGI subyacente. |
| 7 | Python | `python3 -m pip show httpx` | Versión del cliente. |
| 8 | Python | `python3 -m pip show pydantic` | Versión del validador de modelos. |
| 9 | Python | `python3 -m pip show anyio` | Versión de capa async. |
| 10 | Python | `python3 -m unittest --help` | Opciones y filtros disponibles. |
| 11 | Python | `python3 -m json.tool --help` | Validador y formateador JSON; no detecta claves duplicadas por defecto. |
| 12 | Python | `python3 -m zipfile --help` | Capacidades ZIP; no extraer miembros desconocidos. |
| 13 | Python | `python3 -m pydoc html.escape` | Contrato de codificación HTML. |
| 14 | Python | `python3 -m pydoc urllib.parse.urlsplit` | Contrato de análisis de URL; no es validador de seguridad. |
| 15 | Python | `python3 -m pydoc secrets.token_urlsafe` | Generación aleatoria apropiada para tokens. |
| 16 | Python | `python3 -m pydoc hmac.compare_digest` | Comparación de MACs; no sustituye validación del protocolo. |
| 17 | Python | `python3 -m pydoc tempfile.TemporaryDirectory` | Ciclo de vida temporal. |
| 18 | Python | `python3 -m pydoc ipaddress.ip_address` | Interpretación de direcciones. |
| 19 | Python | `python3 -m pydoc zipfile.ZipInfo` | Atributos de miembros; inspeccionar sin extracción. |
| 20 | Node | `node --version` | Versión de runtime. |
| 21 | Node | `node --help` | Opciones; revisar soporte de test. |
| 22 | Node | `node --test --help` | Opciones de runner documentadas localmente. |
| 23 | Node | `npm --version` | Versión del gestor. |
| 24 | Node | `npm ls --depth=0` | Inventario del proyecto propio, no auditoría. |
| 25 | Node | `npm ls next react --depth=0` | Versiones del proyecto Next.js propio. |
| 26 | Node | `npm explain react` | Cadena de dependencias, en copia local. |
| 27 | Git | `git --version` | Versión del cliente. |
| 28 | Git | `git status --short` | Cambios de la copia de aula. |
| 29 | Git | `git diff --stat` | Tamaño del cambio sin mostrar contenido sensible. |
| 30 | Git | `git diff --check` | Detectar defectos de espacios y marcadores en parches. |
| 31 | Git | `git log -1 --format=%H` | Identidad de versión de la copia local. |
| 32 | Docker | `docker --version` | Versión cliente; no arranca contenedores. |
| 33 | Docker | `docker compose version` | Versión Compose; no aplica manifiestos. |
| 34 | Docker | `docker compose config --help` | Revisar opciones; la salida completa de config podría revelar variables. |
| 35 | Nginx | `nginx -v` | Versión de Nginx; no determina parche efectivo. |
| 36 | Nginx | `nginx -V` | Build y módulos; revisar antes de compartir. |
| 37 | Nginx | `nginx -h` | Opciones documentadas localmente. |
| 38 | OpenSSL | `openssl version` | Versión de biblioteca/herramienta. |
| 39 | OpenSSL | `openssl list -digest-algorithms` | Algoritmos anunciados; no todos recomendables. |
| 40 | curl | `curl --version` | Versiones de protocolos y TLS, sin petición. |
| 41 | curl | `curl --help all` | Opciones disponibles; no realizar peticiones fuera de aula. |
| 42 | Linux | `stat --help` | Sintaxis GNU; macOS tiene diferencias. |
| 43 | Linux | `sha256sum --help` | Sintaxis de verificación de bytes. |
| 44 | macOS | `shasum -h` | Sintaxis alternativa; SHA-256 requiere -a 256. |
| 45 | Linux | `umask` | Máscara del shell actual; no prueba permisos existentes. |
| 46 | Linux | `file --version` | Versión del identificador; clasificación no equivale a AV. |
| 47 | Linux | `getconf OPEN_MAX` | Límite de descriptores del proceso; no mide capacidad total. |
| 48 | Linux | `ulimit -n` | Límite de shell; no extrapolar a systemd/contenedores. |
| 49 | ClamAV | `clamscan --version` | Identificar motor y, según build, versión de firmas; no análisis ejecutado. |
| 50 | ClamAV | `clamscan --help` | Opciones y límites, no ejecutar muestras desconocidas. |
| 51 | PDFsig | `pdfsig -v` | Identificar versión; no valida seguridad de parser. |
| 52 | PowerShell | `Get-Command Get-FileHash` | Disponibilidad del comando; no acceso a producción. |
| 53 | PowerShell | `Get-Help Get-FileHash` | Semántica y opciones de cálculo de hash. |
| 54 | PowerShell | `Get-Command Get-Acl` | Disponibilidad del inspector de ACL. |

## Documentación

[Python 3.12](https://docs.python.org/3.12/) · [Node CLI](https://nodejs.org/api/cli.html) · [npm CLI](https://docs.npmjs.com/cli/) · [Git](https://git-scm.com/docs) · [Docker Compose](https://docs.docker.com/compose/) · [Nginx](https://nginx.org/en/docs/) · [OpenSSL](https://docs.openssl.org/) · [curl](https://curl.se/docs/) · [ClamAV](https://docs.clamav.net/). Contrastar con ayuda instalada.
