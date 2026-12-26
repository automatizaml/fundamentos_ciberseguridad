# Anexo C — 99 comandos/consultas de referencia pendientes

[Índice](../README.md). Todos **NO_EJECUTADO en plataforma**; algunos equivalentes locales sí figuran en H. Sólo VM propia desechable y autorizada con versión confirmada, datos de aula, sin secretos/egress ni captura. Los GET/POST de búsqueda van a consola autenticada de sandbox; las filas con 'con query/cuerpo' son recetas esquemáticas, no comandos literales: ver guía L. Las filas de cambio explícito sólo en índice nuevo, previa revisión de colisiones, snapshot y autorización de aula. No incluye reglas drop ni inline. Para Wazuh 4.14 fuentes R797–R809, R826; Suricata 8.0.7 R810–R818, R827; OpenSearch R819–R825/R830–R832. Herramientas Linux varían por distro.

| N.º | Plataforma | Ejemplo | Interpretación | Requisitos/límite |
|---:|---|---|---|---|
| 1 | VM Linux | `cat /etc/os-release` | Determinar distro y release | Comparar soporte, no instalar automáticamente |
| 2 | VM Linux | `uname -m` | Arquitectura | Confirmar binarios compatibles |
| 3 | VM Linux | `hostnamectl` | Identidad/versión host | Sólo aula, no exportar nombre real |
| 4 | VM Linux | `free -h` | Memoria disponible y swap | No equivale a sizing |
| 5 | VM Linux | `df -h` | Espacio por filesystem | Separar volumen índice y snapshot |
| 6 | VM Linux | `df -i` | Inodes | Disco libre no garantiza inodes |
| 7 | VM Linux | `lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS` | Volúmenes | No modificar |
| 8 | VM Linux | `timedatectl status` | Reloj y NTP | No cambiar reloj durante prueba |
| 9 | VM Linux | `ss -lnt` | Listeners TCP | Verificar matriz, no escaneo |
| 10 | VM Linux | `ss -s` | Resumen sockets | No probar remoto |
| 11 | VM Linux | `vmstat 1 5` | Memoria/CPU/IO | Muestra acotada |
| 12 | VM Linux | `iostat -xz 1 5` | I/O si sysstat disponible | No generar carga |
| 13 | VM Linux | `top -b -n 1` | Muestra carga procesos | No publicar cmdline sensible |
| 14 | VM Linux | `systemctl list-unit-files 'wazuh*' 'filebeat*'` | Servicios instalados | Rama clásica, nombres pueden variar |
| 15 | VM Linux | `dpkg-query -W wazuh-manager wazuh-indexer wazuh-dashboard filebeat` | Versiones paquete clásico | Distribución Debian/Ubuntu |
| 16 | VM Linux | `dpkg-query -W wazuh-agent` | Versión agente | Compara manager |
| 17 | Wazuh 4.14 | `systemctl is-active wazuh-manager` | Estado manager | No prueba ingestión |
| 18 | Wazuh 4.14 | `systemctl is-active wazuh-indexer` | Estado indexer | No prueba consultabilidad |
| 19 | Wazuh 4.14 | `systemctl is-active wazuh-dashboard` | Estado dashboard | No prueba ingestión |
| 20 | Wazuh 4.14 | `systemctl is-active filebeat` | Estado transporte clásico | No prueba entrega |
| 21 | Wazuh 4.14 | `systemctl is-active wazuh-agent` | Estado agente | No prueba logcollector |
| 22 | Wazuh 4.14 | `systemctl status wazuh-manager --no-pager` | Estado y errores locales | Puede contener IDs/nombres, redactar |
| 23 | Wazuh 4.14 | `systemctl status wazuh-indexer --no-pager` | Indexer y arranque | No imprimir secretos |
| 24 | Wazuh 4.14 | `systemctl status wazuh-dashboard --no-pager` | Backend UI | No cambiar |
| 25 | Wazuh 4.14 | `systemctl status filebeat --no-pager` | Transporte | No reiniciar |
| 26 | Wazuh 4.14 | `systemctl status wazuh-agent --no-pager` | Agente | No copiar datos del host |
| 27 | Wazuh 4.14 | `journalctl -u wazuh-manager -n 20 --no-pager` | Fallo manager | Sólo VM aula y salida revisada |
| 28 | Wazuh 4.14 | `journalctl -u wazuh-indexer -n 20 --no-pager` | Fallo indexer | No logs cliente |
| 29 | Wazuh 4.14 | `journalctl -u wazuh-dashboard -n 20 --no-pager` | Fallo UI | No credenciales |
| 30 | Wazuh 4.14 | `journalctl -u filebeat -n 20 --no-pager` | Fallo transporte | No credenciales |
| 31 | Wazuh 4.14 | `journalctl -u wazuh-agent -n 20 --no-pager` | Fallo agente | No logs reales |
| 32 | Wazuh 4.14 | `/var/ossec/bin/wazuh-control status` | Procesos Wazuh clásico | Consultar versión/permiso |
| 33 | Wazuh 4.14 | `/var/ossec/bin/agent_control -l` | Agentes registrados | Sólo IDs aula |
| 34 | Wazuh 4.14 | `/var/ossec/bin/wazuh-logtest` | Sesión de prueba de reglas | Input JSONL propio, sin respuesta real |
| 35 | Wazuh 4.14 | `filebeat version` | Versión transporte clásico | No asumir en 5.x |
| 36 | Wazuh 4.14 | `filebeat test config` | Validar config de aula | No cambia servicios; configuración puede referir secretos |
| 37 | Wazuh 4.14 | `stat /var/log/lab26/app.jsonl` | Metadata fixture agente | Ruta precreada aula |
| 38 | Wazuh 4.14 | `stat /var/log/lab26/eve.json` | Metadata EVE aula | Nunca producción |
| 39 | Wazuh 4.14 | `wc -l /var/log/lab26/app.jsonl` | Líneas propias | No indica agente leyó |
| 40 | Wazuh 4.14 | `wc -l /var/log/lab26/eve.json` | Líneas EVE | No indica indexado |
| 41 | Wazuh 4.14 | `jq -c 'select(.lab26.result=="denied")' /var/log/lab26/app.jsonl` | Muestras denegadas | Sólo fixture |
| 42 | Wazuh 4.14 | `jq -c 'select(.event_type=="alert") \| {timestamp,event_type,alert:{signature_id:.alert.signature_id}}' /var/log/lab26/eve.json` | Alertas de red | Sólo EVE propio |
| 43 | Wazuh 4.14 | `jq -c 'select(.rule.id=="100260" or .rule.id==100260) \| {timestamp,id:.rule.id,level:.rule.level}' /var/ossec/logs/alerts/alerts.json` | Alerta de aula | VM sin clientes, formato por versión |
| 44 | Wazuh 4.14 | `jq -c 'select(.rule.id=="100261" or .rule.id==100261) \| {timestamp,id:.rule.id}' /var/ossec/logs/alerts/alerts.json` | Correlación aula | No usar logs reales |
| 45 | Wazuh 4.14 | `jq -c 'select(.rule.id=="100262" or .rule.id==100262) \| {timestamp,id:.rule.id}' /var/ossec/logs/alerts/alerts.json` | Integración EVE | No asumir otras reglas |
| 46 | Suricata 8.0.7 | `suricata --version` | Release | No motor aquí |
| 47 | Suricata 8.0.7 | `suricata --build-info` | Capacidades compiladas | No asume soporte captura |
| 48 | Suricata 8.0.7 | `suricata --list-keywords` | Keywords | Comprobar regla |
| 49 | Suricata 8.0.7 | `suricata --list-app-layer-protos` | Protocolos | No cobertura efectiva |
| 50 | Suricata 8.0.7 | `suricata --list-runmodes` | Runmodes | No activar live |
| 51 | Suricata 8.0.7 | `suricata --dump-config -c "$DIR/lab-suricata.yaml"` | Inspeccionar config efectiva de aula | No publicar datos reales |
| 52 | Suricata 8.0.7 | `suricata -T -c "$DIR/lab-suricata.yaml" -S "$PWD/referencia/suricata-lab.rules" -l "$DIR/configtest"` | Validación sintaxis nativa | DIR nuevo, sin captura, pendiente |
| 53 | Suricata 8.0.7 | `suricata -r "$DIR/lab26.pcap" -c "$DIR/lab-suricata.yaml" -S "$PWD/referencia/suricata-lab.rules" -l "$DIR/replay1"` | Replay PCAP propio | Único cambio: archivos aula, sin red |
| 54 | Suricata 8.0.7 | `tcpdump -nn -r "$DIR/lab26.pcap"` | Disector offline | No interfaz/captura |
| 55 | Suricata 8.0.7 | `tshark -n -r "$DIR/lab26.pcap" -T fields -e frame.number -e ip.src -e ip.dst -e udp.dstport` | Tupla de archivo | No resolver DNS |
| 56 | Suricata 8.0.7 | `file "$DIR/lab26.pcap"` | Identificar contenedor | Archivo generado |
| 57 | Suricata 8.0.7 | `sha256sum "$DIR/lab26.pcap"` | Hash binario | Comparación exacta |
| 58 | Suricata 8.0.7 | `sha256sum "$DIR/lab-suricata.yaml" referencia/suricata-lab.rules` | Versiones de inputs | No incluir config sensible |
| 59 | Suricata 8.0.7 | `wc -l "$DIR/replay1/eve.json"` | Líneas output | No igual a paquetes |
| 60 | Suricata 8.0.7 | `jq -s 'group_by(.event_type) \| map({type:.[0].event_type,n:length})' "$DIR/replay1/eve.json"` | Tipos evento | Sólo salida propia |
| 61 | Suricata 8.0.7 | `jq -c 'select(.event_type=="alert" and .alert.signature_id==1000260) \| {timestamp,alert:{signature_id:.alert.signature_id,rev:.alert.rev,action:.alert.action}}' "$DIR/replay1/eve.json"` | Marcador | No conclusión amenaza |
| 62 | Suricata 8.0.7 | `jq -s '[.[] \| select(.event_type=="alert" and .alert.signature_id==1000260)] \| length' "$DIR/replay1/eve.json"` | Número coincidencias SID | Esperado 1, ver motor |
| 63 | Suricata 8.0.7 | `jq -c 'select(.event_type=="flow") \| {timestamp,src_ip,dest_ip,proto,flow}' "$DIR/replay1/eve.json"` | Contexto flow | No identidad |
| 64 | Suricata 8.0.7 | `jq -c 'select(.event_type=="stats") \| .stats.capture' "$DIR/replay1/eve.json"` | Counters brutos | Revisar backend |
| 65 | Suricata 8.0.7 | `jq -c 'select(.event_type=="stats") \| .stats.flow' "$DIR/replay1/eve.json"` | Estado flow | Puede faltar |
| 66 | Suricata 8.0.7 | `jq -c 'select(.event_type=="stats") \| .stats.decoder' "$DIR/replay1/eve.json"` | Estado decode | Puede faltar |
| 67 | Suricata 8.0.7 | `jq -c 'select(.event_type=="alert") \| .alert.severity' "$DIR/replay1/eve.json"` | Severidad fuente | No level Wazuh |
| 68 | Suricata 8.0.7 | `python3 -B -c 'import json,os;print([str(e["flow_id"]) for l in open(os.environ["DIR"]+"/replay1/eve.json") if "flow_id" in (e:=json.loads(l))])'` | Enteros exactos | Sólo output aula |
| 69 | Suricata 8.0.7 | `stat "$DIR/replay1/eve.json"` | Fecha/tamaño | No prueba completitud |
| 70 | OpenSearch lectura | `GET /` | Versión del cluster | Consola autenticada sandbox |
| 71 | OpenSearch lectura | `GET /_cluster/health` | Health | Green no cobertura |
| 72 | OpenSearch lectura | `GET /_cluster/health/lab26-events-*` | Alcance índice aula | Ver versión/permiso |
| 73 | OpenSearch lectura | `GET /_cat/indices/lab26-events-*?v` | Docs y espacio | No índice nativo |
| 74 | OpenSearch lectura | `GET /_cat/shards/lab26-events-*?v` | Asignación shards | No inferir HA |
| 75 | OpenSearch lectura | `GET /_index_template/lab26-template` | Template | Si existe revisar |
| 76 | OpenSearch lectura | `GET /lab26-events-000001/_mapping` | Tipos | Contrastar contrato |
| 77 | OpenSearch lectura | `GET /lab26-events-000001/_settings` | Configuración | Revisar réplica/shard |
| 78 | OpenSearch lectura | `GET /lab26-events-000001/_count` | Conteo total permitido | Sólo índice ficticio |
| 79 | OpenSearch lectura | `GET /lab26-events-000001/_stats/docs,store` | Tamaño y conteo | Separar primario/réplica |
| 80 | OpenSearch lectura | `GET /lab26-events-000001/_search?size=0` | Conteo búsqueda | Revisar hits.total.relation |
| 81 | OpenSearch lectura | `GET /lab26-events-000001/_doc/evt-a1` | Documento propio | Probar rol a |
| 82 | OpenSearch lectura | `GET /lab26-events-000001/_doc/evt-b1` | Negativo control | Rol a no accede b |
| 83 | OpenSearch lectura | `GET /lab26-events-000001/_count con query term tenant=a` | Conteo por tenant | Cuerpo explícito como guía L |
| 84 | OpenSearch lectura | `GET /lab26-events-000001/_count con query term tenant=b` | Prueba negativa de rol a | 0/denegación según diseño |
| 85 | OpenSearch lectura | `POST /lab26-events-000001/_search con referencia/query-denied.json` | Agregación denegadas | POST búsqueda no escribe docs |
| 86 | OpenSearch lectura | `POST /lab26-events-000001/_search con referencia/query-health.json` | Última recepción | Inventario externo contra ausentes |
| 87 | OpenSearch lectura | `GET /lab26-events-000001/_search con query range timestamp gte/lt` | Ventana de evento | Rango limitado |
| 88 | OpenSearch lectura | `GET /lab26-events-000001/_search con query range received gte/lt` | Ventana de ingesta | No confundir |
| 89 | OpenSearch lectura | `GET /lab26-events-000001/_search con terms por asset y size 0` | Agrupación | Top N no exhaustivo |
| 90 | OpenSearch lectura | `GET /lab26-events-000001/_search con terms por tenant, rol a sin filtro` | Prueba DLS | No acceso b |
| 91 | OpenSearch lectura | `GET /lab26-events-000001/_search con date_histogram fixed_interval=5m` | Serie | Hueco no salud |
| 92 | OpenSearch lectura | `GET /lab26-events-000001/_search con term outcome=allowed` | Control no deny | Debe entrar al índice |
| 93 | OpenSearch lectura | `GET /lab26-events-000001/_search con term kind=auth` | Evento auth | No full-text tenant |
| 94 | OpenSearch cambio aula | `PUT /_index_template/lab26-template con index-template.json` | Crear template propio | No si existe, snapshot y aprobación |
| 95 | OpenSearch cambio aula | `PUT /lab26-events-000001` | Crear índice nuevo | Sólo sandbox propio |
| 96 | OpenSearch cambio aula | `PUT /lab26-events-000001/_create/evt-a1 con ejemplo L` | Crear positivo | No overwrite, usar identidad escritora |
| 97 | OpenSearch cambio aula | `PUT /lab26-events-000001/_create/evt-b1 con fixture de b` | Crear control aislamiento | Sólo escritor b autorizado |
| 98 | OpenSearch cambio aula | `PUT /lab26-events-000001/_create/evt-bad con campo adicional ficticio` | Validar rechazo strict | No dato real, no cambiar template tras rechazo |
| 99 | OpenSearch cambio aula | `PUT /lab26-events-000001/_create/evt-a1 repetido` | Probar 409 | No tratar como éxito hasta verificar hash |
