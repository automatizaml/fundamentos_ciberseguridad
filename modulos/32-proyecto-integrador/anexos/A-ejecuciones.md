# Ejecuciones verificadas en entorno editorial

Python 3.12.16, SQLite 3.55.0, Linux x86_64, FastAPI 0.141.1, Uvicorn 0.52.1, HTTPX 0.28.1, cryptography 50.0.0, PyYAML 6.0.3. Ver registro-pruebas.md. No se instaló pip, ni daemon de contenedores, ni motor PostgreSQL, ni proxy Nginx, ni Prometheus.

| Comando / operación | Observación |
|---|---|
| python3 --version | 3.12.16 |
| python3 -m py_compile app/*.py | sintaxis |
| python3 -m unittest discover -s tests -v | regresión completa en varias etapas |
| python3 -m unittest discover -s tests -q | 94 pruebas aprobadas |
| python3 -m app.demo | flujo JSON; 201,200,404,200,204,404,RESTORE_PENDING |
| python3 -m app.ops | YAML estático sin findings, SLO BREACH, gate HOLD de fixture |
| python3 -m app.supply | firma efímera válida, 20/20 versiones observadas coincidentes |
| python3 -m unittest discover -s tests -p test_loopback.py -v | TLS real, CA válida y rechazo sin confianza |
| python3 -m app.cli --dir TEMP/LAB init | seed privado en temporal |
| python3 -m app.tls_lab TEMP/TLS | CA temporal |
| python3 -m uvicorn app.api:factory --factory --host 127.0.0.1 --port 9443 (cert/clave propios) | servidor TLS temporal, cerrado |
| python3 -m app.client --dir TEMP/LAB --tls TEMP/TLS | create201 own200 cross404 metrics200 logout204 revoked401 |
| python3 -m app.cli --dir TEMP/LAB audit | anclas observadas |
| python3 -m app.cli --dir TEMP/LAB backup snapshot.enc | copia sellada |
| python3 -m app.cli --dir TEMP/LAB ledger ledger.json | ledger creado |
| python3 -m app.cli --dir TEMP/LAB restore snapshot.enc ledger.json candidate.db | RESTORE_PENDING, sesiones revocadas |

Además se ejecutaron 69 invocaciones individuales de los 29 laboratorios locales (regresiones filtradas usando -q equivalente de salida, demos). Todos terminaron correctamente. Los 3 laboratorios de staging no ejecutados. La prueba de cliente/CLI manual se hizo en temporal y localhost:9443; no se ejecutaron curl, los comandos del motor Docker ni sus dependencias. Los directorios de datos y secretos se eliminaron al terminar.

## Filtros individuales

| Laboratorio | Filtros unittest o CLI | Resultado |
|---|---|---|
| L01-arranque | python3 -m app.demo | PASA_LOCAL |
| L02-contratos | readiness,auth_missing,openapi_disabled | PASA_LOCAL |
| L03-tls | tls_verified_api | PASA_LOCAL |
| L04-limites | body_limit,content_encoding,content_type,validation_redacted | PASA_LOCAL |
| L05-host | untrusted_host,security_headers,duplicate_auth | PASA_LOCAL |
| L06-identidad | scrypt,password_not_plain,unknown_wrong_same | PASA_LOCAL |
| L07-rate | login_limit,window_reset,session_cap | PASA_LOCAL |
| L08-sesion | auth_digest_only,auth_wrong_format | PASA_LOCAL |
| L09-revocacion | logout,expiry,disabled_user | PASA_LOCAL |
| L10-tenant | cross_tenant_read,cross_tenant_update,tenant_body_forbidden,tenant_header_ignored | PASA_LOCAL |
| L11-roles | reader_cannot_create,hr_private_reader,readonly_mutation,nonowner_editor,list_hr_private | PASA_LOCAL |
| L12-rotacion | key_rotation,key_separation,nonce_fresh | PASA_LOCAL |
| L13-cifrado | aad_binding,aead_tamper,ciphertext_at_rest,seal_context | PASA_LOCAL |
| L14-versiones | create_read_roundtrip,strict_version,cas_stale | PASA_LOCAL |
| L15-concurrencia | cas_threaded | PASA_LOCAL |
| L16-rollback | multibyte_limit_rolls_back,rollback_version_fault | PASA_LOCAL |
| L17-firma | intent_stale,intent_confirmation,intent_wrong_digest | PASA_LOCAL |
| L18-reintento | intent_idempotency,intent_conflict | PASA_LOCAL |
| L19-rag | retrieval_acl_first,retrieval_suppressed,list_filtered | PASA_LOCAL |
| L20-supresion | suppression_roles | PASA_LOCAL |
| L21-auditoria | audit_chain_and_tamper | PASA_LOCAL |
| L22-metricas | metrics_no_ids | PASA_LOCAL |
| L23-slo | test_slo,python3 -m app.ops | PASA_LOCAL |
| L24-recuperacion | restore_quarantine,backup_tamper,ledger_tamper,restore_never_overwrite | PASA_LOCAL |
| L25-bia | test_recovery | PASA_LOCAL |
| L26-incidente | test_incident | PASA_LOCAL |
| L27-contenedores | test_compose,test_config_parse | PASA_LOCAL |
| L28-cadena | test_supply,python3 -m app.supply | PASA_LOCAL |
| L29-gate | test_gate | PASA_LOCAL |
| L30-compose-staging | STAGING | NO_EJECUTADO |
| L31-postgres-staging | STAGING | NO_EJECUTADO |
| L32-dr-staging | STAGING | NO_EJECUTADO |
