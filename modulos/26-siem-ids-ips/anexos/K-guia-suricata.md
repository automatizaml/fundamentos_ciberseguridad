# Guía operativa Suricata — IDS offline primero, sensor e IPS después de gate

[Índice](../README.md) · [pipeline](../27-suricata-pipeline.md) · [PCAP](../28-pcap.md) · [reglas](../29-reglas-suricata.md)

**Estado:** referencia Suricata 8.0.7. Motor no instalado/ejecutado. Python sí produjo y verificó PCAP de dos datagramas propios. No hay captura, interfaz consultada, paquetes enviados ni cambios de firewall. El taller nativo sólo lectura offline de PCAP generado, en VM desechable propia sin egress y sin privilegios extra. Cualquier sensor real requiere decisión y autorización distintas, cualquier IPS real queda fuera.

## 1. Elegir ubicación antes de instalar

Diagrama del servicio: cliente TLS → firewall o load balancer → Nginx → FastAPI/Odoo → DB. Dibujar puntos de terminación TLS y NAT, redes Docker, Unix sockets, y qué interfaces tienen paquetes legítimamente accesibles. Para tráfico cifrado, IDS no ve contenido de petición; DNS/TLS pueden aportar metadata disponible, la aplicación conoce decisión de autorización. Host virtual cloud no necesariamente tiene mirror de otras instancias. Si proveedor permite mirroring, estudiar coste, privacidad, duplicados y ambos sentidos; no habilitar de prueba en infraestructura real.

Separar dos escenarios:

- **NIDS pasivo**: recibe copia; no está camino crítico. Sensor puede fallar sin cortar negocio, pero deja hueco de visibilidad.
- **IPS inline**: ruta de tráfico atraviesa inspección; disponibilidad y fail-open/fail-closed dependen del mecanismo y política. Decisiones por tipo de tráfico, continuidad, rollback y autorización. No ejecutar inline, NFQUEUE, cambios nftables/iptables ni reglas drop en este curso.

## 2. Aprovisionamiento y control de versión

Elegir release mantenida de Suricata, OS soportado, procedencia de paquete y reglas. Manual [8.0.7 CLI](https://docs.suricata.io/en/suricata-8.0.7/command-line-options.html), [rules](https://docs.suricata.io/en/suricata-8.0.7/rules/intro.html), [EVE](https://docs.suricata.io/en/suricata-8.0.7/output/eve/eve-json-output.html) fijan ejemplos. Si el motor elegido es otro release, revisar compatibilidad. Usar VM de laboratorio con paquete oficial aprovisionado y documentación de esa distro. No ejecutar instalador o descarga en esta tarea. Mantener servicio de captura desactivado en VM offline; si por instalación comienza automáticamente, detener trabajo y revertir VM o aplicar procedimiento explícito de aula autorizado, no activar captura. No utilizar root para leer PCAP propio salvo necesidad justificada del producto.

Consultas NO ejecutadas, sólo motor de aula instalado:

~~~bash
suricata --version
suricata --build-info
suricata --list-keywords
suricata --list-app-layer-protos
suricata --list-runmodes
~~~

Versión y build_info informan capacidad (libpcap, runmodes, features compiladas). Keyword disponible no implica regla válida. Registrar hash de paquete/config/archivo reglas y versión.

## 3. Crear entrada comprobada sin emitir tráfico (ejecutado Python)

Desde raíz del módulo:

~~~bash
python3 -B -c 'import sys; sys.path.insert(0,"codigo"); import pcap_aula as p; print(p.read(p.pcap()))'
~~~

Esperado [b'LAB26-CANARY', b'LAB26-CONTROL']. Para archivo, crearlo dentro de un directorio nuevo y mantener control:

~~~bash
DIR=$(mktemp -d)
export DIR
python3 -B -c 'import os,sys; from pathlib import Path; sys.path.insert(0,"codigo"); import pcap_aula as p; p.write(Path(os.environ["DIR"])/"lab26.pcap")'
sha256sum "$DIR/lab26.pcap"
file "$DIR/lab26.pcap"
~~~

Este procedimiento no envía tráfico. El writer usa modo xb, no sobrescribe archivo. No apuntar a PCAP existente. El hexdump reproducible está en fixtures/pcap-aula.hex. Comparar con Python, no con un motor ausente. La trama Ethernet tiene IP 192.0.2.10→192.0.2.20, UDP 41000→42626; marcadores propios y control. Un PCAP nunca se reinyecta en red.

Si tcpdump/tshark disponibles, **lectura de archivo propio solamente** (no captura de interfaz, no resolución DNS):

~~~bash
tcpdump -nn -r "$DIR/lab26.pcap"
tshark -n -r "$DIR/lab26.pcap" -T fields -e frame.number -e ip.src -e ip.dst -e udp.dstport
~~~

No instalados aquí. Esperados dos UDP misma tupla; diferencia payload. No mostrar payload real.

## 4. Configuración y firma

[Regla propia](../referencia/suricata-lab.rules) restringe IP/puerto/protocolo/sentido y content marcador. SID1000260 rev1. Control LAB26-CONTROL no contiene marcador. El perfil de salida [fragmento YAML](../referencia/suricata-eve-fragment.yaml) no es suricata.yaml completo. Usar configuración completa versionada que trae el paquete; copiarla a DIR (ruta de origen confirmada por distro) y revisar outputs, filetype regular, filename eve.json, alert/flow/stats. No habilitar payload, packet, pcap-log, redis ni notificaciones. Revisar todas las salidas y variables; la sugerencia community-id es opcional, seed coordinado sólo para sensores de aula. No habilitar tráfico ni interfaz. Si el fragmento se fusiona incorrectamente, YAML puede ser válido pero no configuración semántica. No aplicar archivo directamente sobre /etc/suricata/suricata.yaml.

Crear directorios nuevos para configuración-test y replay, usando sólo DIR ya creado. El siguiente es **taller nativo pendiente**; verificar que lab-suricata.yaml sea una copia aprobada, completa y con outputs limitados a aula. Todos los comandos de motor están sin ejecutar:

~~~bash
mkdir "$DIR/configtest" "$DIR/replay1"
suricata -T -c "$DIR/lab-suricata.yaml" -S "$PWD/referencia/suricata-lab.rules" -l "$DIR/configtest"
suricata -r "$DIR/lab26.pcap" -c "$DIR/lab-suricata.yaml" -S "$PWD/referencia/suricata-lab.rules" -l "$DIR/replay1"
~~~

-T prueba config/reglas. -S carga exclusivamente archivo propio, -r offline, -l dirige salida a directorio. No usar -i, --af-packet, -q ni comandos de streaming/red. Si la configuración o permisos requieren root/interfaz/egress, **detener** y revisar; no agregar sudo como arreglo. Modo -r no autoriza red de otro tipo; ejecutar en sandbox. No ejecutar si no se confirma config completa, rutas y límites.

Esperado: proceso finaliza, EVE generado en replay1, al menos salida candidata para marcador SID 1000260 y ninguna para control. Puede haber alertas distintas por configuración interna (registrar). Si motor no emite un alert único de esa regla, conservar salida, comprobar checksum, encabezado, regla cargada, event_type, salida EVE y logs. No provocar otro tráfico. Config test exitoso no garantiza regla semántica.

## 5. Inspeccionar EVE y conservar evidencia

Si replay produjo eve.json de aula:

~~~bash
jq -s 'group_by(.event_type) | map({type:.[0].event_type,n:length})' "$DIR/replay1/eve.json"
jq -c 'select(.event_type=="alert" and .alert.signature_id==1000260) | {timestamp,event_type,src_ip,dest_ip,alert:{signature_id:.alert.signature_id,action:.alert.action,rev:.alert.rev}}' "$DIR/replay1/eve.json"
sha256sum "$DIR/lab26.pcap" referencia/suricata-lab.rules "$DIR/lab-suricata.yaml"
~~~

El flow_id puede superar precisión exacta de ciertos jq/JS; no usar jq numeric como clave canónica. Abrir con Python y proyectar como texto, con sensor/epoch. EVE flow puede registrar ambos datagramas como conversación, no dos identidades distintas. El timestamp PCAP se fijó a fecha histórica para reproducibilidad; no consultar sólo last 15 minutes en dashboard. La regla alert no bloquea, allowed no equivale a acceso autorizado.

El resultado del parser Python es positivo/negativo por payload: no prueba header, motor, buffers ni configuración. Registro de pruebas nativas incluye: versión, hash, state de -T, exit, recuento SID, negativo control, EVE event_type, fecha y tiempo. Si motor produce otra salida, no modificar fixture para ocultarla; colocar diferencia como fallo/revisión.

## 6. Integración a Wazuh

Copiar únicamente líneas EVE propias del replay en VM de aula, no un archivo nativo de producción. Antes de logcollector, logtest del JSON de alerta: phase2 JSON, event_type=alert, alert.signature_id=1000260; 100262 esperado en 4.14 si reglas locales aplicadas. Una línea flow/stats no debería activar 100262. Si prueba no cumple, revisar decoder/rule ID y versión, no copiar procedimientos current a 4.14.

Luego configurar localfile según guía J, validar nuevo evento, confirmar manager alert, indexer y consulta; guardar SID y rule.id separados. EVE stats ayuda a salud, no debe generar alertas de marcador. Controlar retención/volumen, campos seleccionados y mapping; no registrar contenido. No habilitar integración que descargue feeds o envíe datos a terceros.

## 7. Tuning de reglas y salud

El sensor de producción autorizado (proyecto posterior) debe medir tasa por sensor/época, capturados y drops, CPU por hilo, flow/stream memcaps, decoder/app-layer, tiempo de salida, disco. No universalizar denominadores; confirmar qué significa kernel_packets en backend. Deltas de contadores con reset unknown; ráfagas y reordenamiento no se resuelven elevando memoria sin medir. Objetivo de onboarding es cobertura y costo, no alertas máximas.

Reglas baseline: inventario/política, SID/rev, fuente/licencia, versión, prueba positiva/negativa, digest. Actualización a candidato y comparación offline con mismo PCAP y más fixtures autorizados. Suricata-update puede descargar, no ejecutarlo aquí. Threshold/suppression limita avisos según mecanismo; no deducir que limita drop en IPS. No se ensaya IPS ni acciones disruptivas. Tras prueba, conservar evidencia redactada y descartar VM siguiendo procedimiento. Gate nativo pendiente.
