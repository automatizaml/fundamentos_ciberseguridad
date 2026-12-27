# Catálogo técnico de referencia: 80 comandos y operaciones

**No ejecutados como conjunto.** Sólo host/VM y servicios del laboratorio propios, versión comprobada, permisos mínimos y datos sintéticos. No imprimir secretos ni archivos completos de configuración/env. Los comandos Python probados se listan por separado. Consultas no equivalen a auditoría, y cambios requieren autorización/reversión. No usar nombres de sistemas reales.

## Host, identidad, red y tiempo
| # | Consulta | Interpretación/precaución |
|---:|---|---|
| 1 | id | UID, GID y grupos; revisar acceso privilegiado |
| 2 | uname -sr | versión kernel en host |
| 3 | cat /etc/os-release | distribución (no secretos) |
| 4 | uptime | carga y tiempo activo, no disponibilidad de servicio |
| 5 | free -m | RAM/cache disponible |
| 6 | df -h . | capacidad filesystem |
| 7 | df -i . | inodos |
| 8 | findmnt -T . | montaje y opciones |
| 9 | stat -c '%a %U %G %n' .lab32 | permisos del propio directorio |
| 10 | stat -c '%a %n' .lab32/keys.json | modo sin leer contenido |
| 11 | getfacl .lab32 | ACL de directorio propio, paquete requerido |
| 12 | ls -ld .lab32 .lab32-tls | propietario/permisos |
| 13 | timedatectl status | hora/zona/sync |
| 14 | date -u +%FT%TZ | referencia UTC |
| 15 | ip -br addr | interfaces locales, no escanear |
| 16 | ip route show | rutas locales |
| 17 | ss -lnt | listeners, alcance direcciones |
| 18 | ss -lnt 'sport = :8443' | puerto edge loopback |
| 19 | systemctl --failed | fallas de servicios de VM |
| 20 | systemctl show LAB.service -p User -p Group -p NoNewPrivileges | identidad y NNP de unidad de aula |
| 21 | journalctl --disk-usage | tamaño journal, no contenido |
| 22 | ssh -G localhost | config cliente efectiva, no conexión |
| 23 | git status --short | cambios; verificar ausencia de archivos runtime |
| 24 | git diff --check | whitespace, no secret scanner |
| 25 | git log -1 --format='%h %s' | commit del curso |
| 26 | git check-ignore .lab32/keys.json | regla ignore, no remueve historial |

## TLS, HTTP y Python (sólo destinos loopback propios)
| # | Consulta/ensayo | Interpretación |
|---:|---|---|
| 27 | openssl version | versión CLI |
| 28 | openssl x509 -in .lab32-tls/server.pem -noout -dates | ventana UTC del cert aula |
| 29 | openssl x509 -in .lab32-tls/server.pem -noout -ext subjectAltName | SAN |
| 30 | openssl verify -CAfile .lab32-tls/ca.pem .lab32-tls/server.pem | cadena local, no handshake |
| 31 | openssl s_client -connect 127.0.0.1:9443 -CAfile .lab32-tls/ca.pem -verify_ip 127.0.0.1 -verify_return_error | handshake propio; cerrar stdin/salida; no -k |
| 32 | curl --cacert .lab32-tls/ca.pem https://127.0.0.1:9443/live | proceso |
| 33 | curl --cacert .lab32-tls/ca.pem https://127.0.0.1:9443/ready | DB y flag |
| 34 | curl -i --cacert .lab32-tls/ca.pem https://127.0.0.1:9443/me | 401 sin token |
| 35 | curl --cacert .lab32-tls/ca.pem https://127.0.0.1:8443/metrics | 404 edge esperado |
| 36 | python3 --version | intérprete |
| 37 | python3 -c "import sqlite3; print(sqlite3.sqlite_version)" | motor Python |
| 38 | python3 -m pip check | coherencia entorno seleccionado; no seguridad |
| 39 | python3 -m app.supply | inventario parcial y firma efímera |
| 40 | python3 -m app.ops | modelo SLO/gate/static YAML |
| 41 | python3 -m unittest discover -s tests -v | regresión del módulo |
| 42 | python3 -m app.demo | flujo sintético temporal |
| 43 | python3 -m app.client --edge | crea fixture local, pruebas de status; requiere edge |

## Contenedores y proxy (consulta)
| # | Consulta | Interpretación |
|---:|---|---|
| 44 | docker version | cliente y daemon; propio |
| 45 | docker compose version | versión Compose |
| 46 | docker compose config --quiet | sintaxis/render; no imprimir secretos |
| 47 | docker compose ps | servicios/puertos del proyecto |
| 48 | docker compose images | imagen efectiva |
| 49 | docker compose top | procesos propios |
| 50 | docker stats --no-stream | recursos; no extrapolar |
| 51 | docker compose exec api id | UID/GID real |
| 52 | docker compose exec api cat /proc/self/status | capacidades y NNP, revisar antes compartir |
| 53 | docker inspect --format '{{.HostConfig.ReadonlyRootfs}}' CONTENEDOR_LAB | RO efectiva |
| 54 | docker inspect --format '{{.HostConfig.CapDrop}}' CONTENEDOR_LAB | capacidades retiradas |
| 55 | docker inspect --format '{{.Config.User}}' CONTENEDOR_LAB | usuario |
| 56 | docker inspect --format '{{.HostConfig.Privileged}}' CONTENEDOR_LAB | privilegiado esperado false |
| 57 | docker network inspect lab32_private --format '{{.Internal}}' | interna; nombre verificar |
| 58 | docker compose exec edge nginx -t -c /etc/nginx/lab.conf | valida config sandbox |
| 59 | docker compose exec prometheus promtool check config /etc/prometheus/prometheus.yml | config nativa |
| 60 | docker compose exec prometheus promtool check rules /etc/prometheus/rules.yml | reglas PromQL |
| 61 | docker compose logs --tail=20 edge | sólo logs ficticios; pueden contener URI |

## PostgreSQL (sólo conexión LAB con rol runtime)
| # | Consulta | Interpretación |
|---:|---|---|
| 62 | SELECT version(); | motor y versión |
| 63 | SELECT current_user,session_user; | rol de sesión/efectivo |
| 64 | SELECT rolname,rolsuper,rolbypassrls FROM pg_roles WHERE rolname=current_user; | no bypass |
| 65 | SELECT relname,relrowsecurity,relforcerowsecurity FROM pg_class WHERE relname='docs'; | flags RLS |
| 66 | SELECT tablename,policyname,cmd FROM pg_policies WHERE schemaname='lab32'; | políticas declaradas |
| 67 | SELECT current_setting('lab32.tenant',true); | contexto; sin datos reales |
| 68 | SELECT has_table_privilege(current_user,'lab32.docs','SELECT'); | permiso tabla, no filas |
| 69 | SELECT count(*) FROM lab32.docs; | resultado bajo contexto efectivo |
| 70 | SHOW search_path; | rutas schemas |
| 71 | SHOW statement_timeout; | límite consulta |
| 72 | SHOW lock_timeout; | límite lock |
| 73 | SELECT ssl,version FROM pg_stat_ssl WHERE pid=pg_backend_pid(); | conexión propia; TLS pendiente |
| 74 | SELECT pg_size_pretty(pg_database_size(current_database())); | tamaño aula, no contenido |

## Cambios sólo LAB: autorización y control de destino previos
| # | Operación | Riesgo y verificación |
|---:|---|---|
| 75 | python3 -m app.cli init | directorio nuevo, usuarios sintéticos; no sobrescribir |
| 76 | python3 -m app.tls_lab .lab32-tls | CA efímera local, no instalar confianza global |
| 77 | docker compose up -d api edge | inicia sólo proyecto propio, verificar puertos |
| 78 | docker compose --profile monitor down | detiene proyecto, sin -v, confirmar dependencias |
| 79 | BEGIN; SELECT set_config('lab32.tenant','lab-a',true); SELECT count(*) FROM lab32.docs; ROLLBACK; | contexto transaccional propio, no cambiar real |
| 80 | python3 -m app.cli restore snapshot-01.enc ledger-01.json candidate-01.db | crea candidato en cuarentena, no reemplaza |

Fuentes: [documentación primaria](../referencia/fuentes.md), [módulo 21](../../21-hardening-linux/README.md), [módulo 22](../../22-seguridad-contenedores/README.md), [módulo 18](../../18-seguridad-bases-datos/README.md). Los comandos con "CONTENEDOR_LAB" requieren nombre confirmado del proyecto; no se usan contra otro servicio.
