# Fuentes primarias y control de versión

Consulta editorial 27-12-2026. Versiones de ejecución: ver registro-pruebas. Las referencias a documentación actualizada requieren comprobar versión concreta antes de operar. No se reproduce texto de normas de pago. Los mecanismos, código, requisitos y ejercicios del curso son ejemplos originales y no constituyen certificación o validación de infraestructura real.

## R1001
[PostgreSQL 17: Row Security Policies](https://www.postgresql.org/docs/17/ddl-rowsecurity.html), [Roles](https://www.postgresql.org/docs/17/role-attributes.html), [Explicit Locking](https://www.postgresql.org/docs/17/explicit-locking.html), [SET](https://www.postgresql.org/docs/17/sql-set.html), [backup](https://www.postgresql.org/docs/17/backup.html). RLS, FORCE, roles, transacción, advisory locks y backup/PITR. SQL de módulo no ejecutado nativamente.

## R1002
[SQLite Online Backup API](https://sqlite.org/backup.html), [WAL](https://sqlite.org/wal.html), [transacciones](https://sqlite.org/lang_transaction.html). Motor local probado, no extrapolar a PG ni backups de filestore.

## R1003
[FastAPI: HTTPS](https://fastapi.tiangolo.com/es/deployment/https/), [Uvicorn settings](https://www.uvicorn.org/settings/), [Nginx TLS](https://nginx.org/en/docs/http/ngx_http_ssl_module.html), [Nginx proxy](https://nginx.org/en/docs/http/ngx_http_proxy_module.html), [RFC 8446 TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446). TLS del aula real Uvicorn; proxy candidato.

## R1004
[Docker Compose services](https://docs.docker.com/reference/compose-file/services/), [networks](https://docs.docker.com/reference/compose-file/networks/), [secrets](https://docs.docker.com/compose/how-tos/use-secrets/), [Docker Engine security](https://docs.docker.com/engine/security/). Revisar versión instalada y runtime; YAML no prueba daemon.

## R1005
[Cryptography AEAD](https://cryptography.io/en/latest/hazmat/primitives/aead/), [Ed25519](https://cryptography.io/en/latest/hazmat/primitives/asymmetric/ed25519/), [Python hashlib](https://docs.python.org/3/library/hashlib.html), [secrets](https://docs.python.org/3/library/secrets.html), [hmac](https://docs.python.org/3/library/hmac.html). AES-GCM, nonce, AAD, KDF, token y firma de manifiesto de aula.

## R1006
[OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/), [Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), [Input Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html). Seleccionar edición/requisitos según arquitectura, no conformidad.

## R1007
[Prometheus alert rules](https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/), [configuration](https://prometheus.io/docs/prometheus/latest/configuration/configuration/), [functions](https://prometheus.io/docs/prometheus/latest/querying/functions/). Regla candidata no ejecutada con motor ni promtool.

## R1008
[GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use), [artifact attestations](https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations), [CycloneDX specification](https://cyclonedx.org/specification/), [SPDX](https://spdx.dev/). Workflow de referencia no instalado; inventario de paquetes no es SBOM formal.

## R1009
[NIST SP 800-61 Rev.3 (abril 2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final), [NIST CSF 2.0](https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final), [NIST SP 800-34 Rev.1](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final). Respuesta, gestión y continuidad. No certificación ni mandato universal.

## R1010
[Fuentes legales verificadas del módulo 31](../../31-legislacion-privacidad/referencia/fuentes.md), y [referencias generales del curso](../../../docs/referencias.md). Revisar fecha del hecho, Ley 21.855 y marco vigente. Este proyecto no emite informe jurídico ni evalúa sistemas concretos.

## R1011
[Python unittest](https://docs.python.org/3/library/unittest.html), [sqlite3](https://docs.python.org/3/library/sqlite3.html), [FastAPI testing](https://fastapi.tiangolo.com/tutorial/testing/), [HTTPX ASGI transport](https://www.python-httpx.org/advanced/transports/), [Pydantic strict mode](https://docs.pydantic.dev/latest/concepts/strict_mode/). Distinción prueba ASGI y TLS local.
