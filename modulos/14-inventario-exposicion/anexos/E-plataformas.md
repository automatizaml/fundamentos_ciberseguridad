# E — Consultas de plataforma sobre recursos propios preidentificados

[Volver al módulo](../README.md)

Referencia de sintaxis, **no ejecutada** en esta edición. El aula no instala Docker, no configura Nginx ni consulta servicios del host, cuentas cloud o bases de datos. Los nombres LAB14_API_FIXTURE y api-lab.service son marcadores de un recurso de prueba que tendría que existir previamente en una VM aislada administrada por el estudiante; no se proporcionan despliegues. No ejecutar estas consultas en producción ni ampliar a recursos no aprobados. Seleccionar propiedades mínimas, evitar volcados completos, credenciales, argumentos de procesos, secretos y variables de entorno. No interpretar un comando exitoso como prueba de alcance externo.

| Plataforma / contexto | Consulta sobre fixture hipotético | Interpretación y límite |
|---|---|---|
| Linux systemd | `systemctl show api-lab.service --property=LoadState,ActiveState,SubState,UnitFileState` | Carga, actividad, subestado y habilitación son campos distintos. |
| Linux systemd | `systemctl is-active api-lab.service` | Estado activo; no indica escucha. Retorno distinto de cero puede ser estado válido. |
| Linux systemd | `systemctl is-enabled api-lab.service` | Habilitación no equivale a ejecución ni política de red. |
| Linux systemd | `systemctl show api-lab.socket --property=LoadState,ActiveState,SubState` | Estado de socket de activación; no demuestra una aplicación disponible. |
| Linux systemd | `systemctl show api-lab.service --property=MainPID` | PID en ese instante; puede ser cero o cambiar. |
| Docker | `docker container inspect --format '{{json .NetworkSettings.Ports}}' LAB14_API_FIXTURE` | Publicaciones registradas en ese contenedor; no prueba alcance ni reglas efectivas. |
| Docker | `docker container inspect --format '{{.Image}}' LAB14_API_FIXTURE` | Identificador de imagen del contenedor. No confundir con manifest digest remoto. |
| Docker | `docker container inspect --format '{{.State.Status}}' LAB14_API_FIXTURE` | Estado del contenedor, no prueba salud de aplicación. |
| Docker | `docker container inspect --format '{{.HostConfig.NetworkMode}}' LAB14_API_FIXTURE` | Modo declarado del contenedor; verificar semántica según motor. |
| Docker | `docker container inspect --format '{{.State.StartedAt}}' LAB14_API_FIXTURE` | Inicio del contenedor; evidencia temporal, no identidad permanente. |
| Docker Compose, directorio aislado aprobado | `docker compose config --services` | Nombres del modelo resuelto; no runtime. No usar salida completa, que podría contener secretos. |
| Docker Compose, mismo fixture | `docker compose config --images` | Referencias declaradas; un tag no fija contenido. |
| Windows PowerShell, proceso de la propia sesión | `Get-NetTCPConnection -OwningProcess $PID -State Listen` | Sockets TCP en escucha de la sesión propia exclusivamente; vacío puede ser normal. |
| Windows PowerShell, proceso propio | `Get-NetUDPEndpoint -OwningProcess $PID` | Endpoints UDP de la sesión propia; no equivalen a TCP LISTEN. |
| macOS, shell propio | `lsof -nP -a -p $$ -iTCP -sTCP:LISTEN` | Filtro por PID de ese shell y estado; shell puede no tener socket. |
| macOS, shell propio | `lsof -nP -a -p $$ -iUDP` | Filtro por proceso y UDP, sin resolver nombres. |
| PostgreSQL, sesión establecida previamente en BD ficticia aislada | `SHOW listen_addresses;` | Configuración de bind del servidor; no confirma puerto alcanzable ni pg_hba.conf. |
| PostgreSQL, misma sesión | `SHOW port;` | Puerto configurado; no publicación Docker o NAT. |
| PostgreSQL, misma sesión | `SHOW ssl;` | Configuración SSL; no garantiza TLS en todas las conexiones. |
| PostgreSQL, misma sesión | `SHOW server_version;` | Versión reportada, no inventario de extensiones, parches o bibliotecas. |

Para Linux con sockets propios reales, usar el laboratorio D, que construye el filtro exacto sobre el endpoint que acaba de crear. No extraer tablas completas del host. Para AWS, revisar las reglas ya exportadas y saneadas de un recurso autorizado, sin APIs en el aula; practicar en el modelo I. Para Nginx, usar la matriz de rutas del laboratorio J con información declarada y saneada; evitar publicar configuración completa. Referencias R210–R225 en [bibliografía](../../../docs/referencias.md).
