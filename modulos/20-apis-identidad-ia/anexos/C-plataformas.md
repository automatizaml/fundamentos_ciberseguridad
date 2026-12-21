# Anexo C — 70 referencias de plataforma no ejecutadas

[Índice](../README.md)

Consultas de versión/ayuda y diagnóstico de copias propias, no verificadas individualmente en esta sesión. No instalar componentes, no abrir sockets, no consultar infra real, no volcar secretos o entorno. Comparar versión y documentación oficial. Para herramientas de proyecto, sólo copia de aula. Diferencias POSIX/PowerShell/macOS según instalación.

| N.º | Plataforma | Comando de referencia | Interpretación |
|---:|---|---|---|
| 1 | Python | `python3 --version` | Intérprete, comparar con registro; no instala |
| 2 | Python | `python3 -m pip --version` | Entorno del gestor |
| 3 | Python | `python3 -m pip list` | Inventario local, no SBOM ni auditoría |
| 4 | Python | `python3 -m pip check` | Dependencias declaradas compatibles |
| 5 | Python | `python3 -m pip show PyJWT` | Versión exacta de verificador |
| 6 | Python | `python3 -m pip show cryptography` | Biblioteca criptográfica instalada |
| 7 | Python | `python3 -m pip show fastapi` | Framework de API |
| 8 | Python | `python3 -m pip show starlette` | Capa ASGI |
| 9 | Python | `python3 -m pip show httpx` | Cliente ASGI in-process |
| 10 | Python | `python3 -m pip show pydantic` | Validación de tipos/modelos |
| 11 | Python | `python3 -m pip show anyio` | Runtime async |
| 12 | Python | `python3 -m unittest --help` | Filtros y discovery |
| 13 | Python | `python3 -m pydoc hashlib.scrypt` | KDF y parámetros |
| 14 | Python | `python3 -m pydoc hmac.compare_digest` | Comparación de MAC |
| 15 | Python | `python3 -m pydoc secrets.token_urlsafe` | CSPRNG |
| 16 | Python | `python3 -m pydoc sqlite3.connect` | Conexiones/transacciones |
| 17 | Python | `python3 -m pydoc sqlite3.Connection` | Context manager y rollback |
| 18 | Python | `python3 -m pydoc threading.Barrier` | Sincronización de laboratorio |
| 19 | Python | `python3 -m pydoc tempfile.TemporaryDirectory` | Directorio temporal privado |
| 20 | Python | `python3 -m pydoc base64.urlsafe_b64encode` | Codificación, no cifrado |
| 21 | Python | `python3 -m pydoc dataclasses.replace` | Reemplazo de estado inmutable |
| 22 | Python | `python3 -m pydoc time.time` | Reloj epoch; uso y límites |
| 23 | Python | `python3 -m pydoc jwt.decode` | API PyJWT instalada; no decodificar sin verificación |
| 24 | Python | `python3 -m pydoc httpx.ASGITransport` | Transporte en memoria |
| 25 | Python | `python3 -m pydoc cryptography.hazmat.primitives.asymmetric.rsa` | API RSA de biblioteca |
| 26 | Python | `python3 -m pydoc cryptography.hazmat.primitives.asymmetric.ec` | API ECDSA |
| 27 | Node | `node --version` | Versión runtime Next.js |
| 28 | Node | `node --help` | Opciones runtime |
| 29 | Node | `npm --version` | Versión npm |
| 30 | Node | `npm ls next react --depth=0` | Inventario proyecto propio en copia vacía de secretos |
| 31 | Node | `npm ls --depth=0` | Dependencias directas; no auditoría |
| 32 | Node | `npm explain next` | Ruta dependencia |
| 33 | Git | `git --version` | Cliente |
| 34 | Git | `git status --short` | Estado de copia propia |
| 35 | Git | `git diff --stat` | Tamaño del cambio sin contenido |
| 36 | Git | `git diff --check` | Whitespace, no test de seguridad |
| 37 | Git | `git log -1 --format=%H` | Identidad de revisión |
| 38 | Docker | `docker --version` | Versión cliente, sin contenedor |
| 39 | Docker | `docker compose version` | Versión Compose |
| 40 | Docker | `docker compose config --help` | Revisar opciones; no ejecutar config que exponga valores |
| 41 | Docker | `docker info --help` | Referencia, no extraer inventario del host real |
| 42 | Nginx | `nginx -v` | Versión, no parche efectivo |
| 43 | Nginx | `nginx -V` | Build y módulos; resguardar rutas |
| 44 | Nginx | `nginx -h` | Opciones; no aplicar config |
| 45 | OpenSSL | `openssl version` | Versión crypto |
| 46 | OpenSSL | `openssl list -signature-algorithms` | Algoritmos de firma disponibles, no todos recomendados |
| 47 | OpenSSL | `openssl list -digest-algorithms` | Catálogo, no seleccionar por disponibilidad |
| 48 | OpenSSL | `openssl pkey -help` | Opciones de llave; no leer llaves reales |
| 49 | curl | `curl --version` | Protocolos y TLS, sin solicitud |
| 50 | curl | `curl --help all` | Referencia CLI; sin usar contra destinos |
| 51 | PostgreSQL | `psql --version` | Cliente, no motor |
| 52 | PostgreSQL | `psql --help` | Opciones; no conectar a una base real |
| 53 | PostgreSQL | `pg_config --version` | Versión instalación de desarrollo |
| 54 | PostgreSQL | `pg_isready --help` | Referencia sin probe de red |
| 55 | SQLite | `sqlite3 --version` | CLI si está instalada; módulo Python puede ser otra versión |
| 56 | SQLite | `sqlite3 -help` | Referencia; no abrir base existente |
| 57 | Redis | `redis-cli --version` | Versión CLI, sin conexión |
| 58 | Redis | `redis-cli --help` | Opciones; no consultar/volcar Redis real |
| 59 | Linux | `date -u` | UTC del shell, no prueba sincronización remota |
| 60 | Linux | `timedatectl --help` | Referencia; no cambiar reloj |
| 61 | Linux | `ulimit -n` | Límite descriptores de shell, no proceso productivo |
| 62 | Linux | `umask` | Máscara actual, no prueba permisos de archivos |
| 63 | Linux | `stat --help` | Sintaxis GNU; macOS distinta |
| 64 | macOS | `shasum -h` | Hash CLI; usar sólo fixtures |
| 65 | macOS | `sw_vers` | Versión SO propia |
| 66 | Windows | `Get-Command Get-Date` | Disponibilidad PowerShell |
| 67 | Windows | `Get-Help Get-Date` | Formato fecha; no cambiar reloj |
| 68 | Windows | `Get-Command Get-FileHash` | Disponibilidad hash |
| 69 | Windows | `Get-Help Get-FileHash` | Hash de fixtures, no credenciales |
| 70 | Windows | `Get-Command Get-Acl` | Disponibilidad inspector ACL |

Documentación: [Python 3.12](https://docs.python.org/3.12/), [PyJWT](https://pyjwt.readthedocs.io/), [FastAPI](https://fastapi.tiangolo.com/), [Next.js](https://nextjs.org/docs), [PostgreSQL 17](https://www.postgresql.org/docs/17/), [Redis](https://redis.io/docs/), [Docker](https://docs.docker.com/), [Nginx](https://nginx.org/en/docs/), [OpenSSL](https://docs.openssl.org/).
