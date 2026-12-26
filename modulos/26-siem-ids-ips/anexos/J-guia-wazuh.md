# Guía operativa de Wazuh — de VM vacía al primer evento útil

[Índice](../README.md) · [arquitectura](../14-wazuh.md) · [reglas](../18-reglas-wazuh.md) · [referencias](../referencia/README.md)

**Estado:** secuencia de staging preparada, NO_EJECUTADA en Wazuh. Aquí no hay instalaciones, cuentas, red ni VM remota. Referencia de sintaxis 4.14; comprobar soporte y advisories vigentes antes de elegir versión, y usar manual de la versión instalada. Current documentaba 5.x a la fecha de consulta; los procedimientos de 5.x no son intercambiables. Una configuración 4.14 se utiliza para enseñar arquitectura y compatibilidad, no como recomendación de iniciar una instalación en software sin apoyo. No activar AR (Active Response), integraciones de terceros, egress, notificaciones ni exposición pública. No realizar cambios en VPS de clientes.

## 1. Arquitectura y elección

Un SIEM all-in-one piloto aloja tres funciones lógicas: servidor, indexer y dashboard. Es apropiado para aprender porque la integración es más simple; no tiene resiliencia al fallo de ese nodo. Necesitarás un segundo host/VM como agente de aula, opcionalmente un tercero como sensor de red offline. No usar servidor principal de Firmatraza, Deepquery, Odoo ni portátil personal con datos. El host donde se instala debe tener capacidad reservada y arquitectura soportada por la versión.

| Pregunta | Redacción de aceptación |
|---|---|
| ¿En qué SO/arquitectura se instala? | versión y arch soportadas por manual, fecha de parche, imagen base y snapshot |
| ¿Dónde se guardan datos? | volumen de índice, reserva de libre, política de retención, backing store de backups |
| ¿Quién accede? | operador nominal, no publicar UI/API; operador y analista diferentes |
| ¿Qué ingresa? | sólo audit JSONL ficticio, health y FIM de carpeta inocua |
| ¿Qué se excluye? | payload, PII, documento, prompts, datos de host personal y cualquier destino externo |
| ¿Cómo salir? | VM descartable, restore snapshot, mantener evidencia de aula fuera de ella |

La recomendación de Quickstart 4.14, para su perfil de alertas indexadas, es 4 vCPU / 8 GiB / 50 GB (1–25 agentes), no un sizing universal. Reserva espacio para snapshots fuera del volumen. Dimensionar primero con [capacidad.py](../codigo/capacidad.py) y repetir con EPS/bytes observados cuando exista piloto.

## 2. Preparación de red y certificados

Matriz 4.14 (defaults, TCP salvo configuración explícita):

| Origen | Destino | Puerto | Razón | Restricción |
|---|---|---:|---|---|
| agente | manager | 1514 | eventos | red privada, sólo agentes inventariados |
| agente | manager | 1515 | enrollment | sólo onboarding controlado |
| dashboard/operador autorizado | API manager | 55000 | administración | interno; usuario nominal |
| transporte/servicios autorizados | indexer | 9200 | API datos | interno; usuario escritor/lector separado |
| nodos manager | nodos manager | 1516 | cluster | no necesario all-in-one |
| nodos indexer | nodos indexer | 9300–9400 | cluster | no necesario all-in-one |
| estación admin | dashboard | 443 | HTTPS | red administrativa, no público |

Wazuh 5.x current utiliza 1517 TCP para agentes 5.x; legacy 4.x usa 1514/1515 si habilitado. No abrir todos los puertos en un router. Revisar firewall **sin cambiarlo** en este taller y comparar listeners de la VM con la matriz deseada; si la topología es distinta, detener y adaptar el plan con responsable. El dashboard no tiene por qué publicar el indexer ni la API al mismo origen donde se ven páginas. Usar DNS privado o nombres de laboratorio, CA de aula de confianza, validación de nombre y hora. No introducir certificados del curso en almacenes de producción. No registrar certificado privado ni contraseña.

En VM provisionada, consultas de alcance propio:

~~~bash
cat /etc/os-release
uname -m
free -h
df -h
timedatectl status
systemctl list-unit-files 'wazuh*' 'filebeat*'
ss -lnt
~~~

Estas consultas nativas NO se ejecutaron aquí (salvo versiones OS/CLI genéricas indicadas en registro). Inspeccionar sólo VM de aula. Si los servicios no existen, no inferir fallo, puede no estar instalado.

## 3. Aprovisionamiento oficial, no instalación ciega

1. Seleccionar release mantenida y manual versionado. Para comprender la rama de trabajo consultar [Quickstart 4.14](https://documentation.wazuh.com/4.14/quickstart.html), [arquitectura 4.14](https://documentation.wazuh.com/4.14/getting-started/architecture.html) y [arquitectura current](https://documentation.wazuh.com/current/getting-started/architecture.html). Verificar OS/arch y cambios de migración.
2. Elegir instalación asistida all-in-one para VM descartable o instalación por componentes. La asistida crea configuración/certificados/credenciales y servicios; su ejecución es un cambio privilegiado. El estudiante debe revisar los pasos oficiales, procedencia, firma/checksum según distribución y dependencias antes de ejecutar. No utilizar un comando curl-pipe-shell que provenga de un tercero. No ejecutamos instalador ni descargamos paquetes.
3. Definir egress de aprovisionamiento autorizado para repositorios oficiales (separado de la fase offline), revisar coste, realizar snapshot base, registrar versión exacta y configuración sin secretos.
4. Tras instalar según guía oficial, verificar versión de los componentes en paquete y estado, iniciar sesión sólo por red admin con credencial de aula, cambiar/administrar credenciales conforme manual. Que aparezca login no valida pipeline.
5. Antes de inscribir agente, verificar plano indexer/dashboard y certificados por versión. No seguir si estado inesperado, disco insuficiente, TLS inválido, listener público o notificación habilitada.

En Ubuntu/Debian de aula (observación), ejemplos de verificación clásicos:

~~~bash
dpkg-query -W wazuh-manager wazuh-indexer wazuh-dashboard filebeat
systemctl is-active wazuh-manager
systemctl is-active wazuh-indexer
systemctl is-active wazuh-dashboard
systemctl is-active filebeat
systemctl status wazuh-manager --no-pager
~~~

La distribución instalada y arquitectura 5.x pueden usar nombres diferentes. No ejecutar start/restart por ensayo: identificar problema y hacer cambio autorizado con snapshot. Los logs de servicios de VM son para análisis local; no publicar salida de procesos, variables ni credenciales. En instalación clásica, Filebeat puede estar local; estado active no prueba entrega. Separar prueba de cada enlace.

## 4. Inscribir un agente desechable

Leer [enrollment 4.14](https://documentation.wazuh.com/4.14/user-manual/agent/agent-enrollment/index.html) y [grupos](https://documentation.wazuh.com/4.14/user-manual/agent/agent-management/grouping-agents.html). En dashboard seleccionar despliegue de agente para el OS correcto, versión compatible y endpoint privado del manager. Revisar los comandos que la UI genera para ESA versión, no copiar comandos de un post ajeno. No exponer 1515 ni desactivar TLS. Inscribir identidad nueva (host aula-agent-a) con datos ficticios; no copiar client.keys, auth token o contraseña al repositorio. Confirmar agent ID en inventario, grupo con perfil de mínimo alcance, nombre y fecha de último contacto.

Desde VM agente de aula, observar:

~~~bash
dpkg-query -W wazuh-agent
systemctl is-active wazuh-agent
systemctl status wazuh-agent --no-pager
~~~

En manager clásico, según permisos de aula, herramientas versionadas de inventario (no extraer claves):

~~~bash
/var/ossec/bin/agent_control -l
/var/ossec/bin/wazuh-control status
~~~

Reconciliar número de agentes esperados vs registrados y último evento. Evitar afirmar “funciona” sólo porque aparece activo. Si no registra, revisar versión, red de laboratorio, nombre y CA, status del agente y manager; si está disconnected comprobar rutas permitidas y timestamp. No permitir más orígenes por comodidad. Si duplicado, comprobar clonación/ID y usar proceso oficial de retiro/reinscripción, no reutilizar estado.

## 5. Primer contrato, decodificación local, regla 100260

El archivo fixtures/wazuh-input.jsonl contiene exactamente tres registros JSON de aula. No corresponde a archivo de logs real. Leer:

~~~bash
python3 -B -m json.tool referencia/index-template.json
jq -c . fixtures/wazuh-input.jsonl
~~~

Primero verificar XML de reglas en el equipo del curso:

~~~bash
python3 -B -c 'import xml.etree.ElementTree as E; r=E.parse("referencia/wazuh-local-rules.xml"); print([(x.attrib["id"],x.attrib["level"]) for x in r.findall("rule")])'
~~~

Esperado IDs 100260 level5, 100261 level9, 100262 level4. Esto es sintaxis XML, **no** prueba engine. En manager 4.14 preprovisionado, revisar IDs para no colisionar con reglas locales y comparar el fragmento con archivo local del manager (/var/ossec/etc/rules/local_rules.xml o archivos locales aplicados por configuración; confirmar por versión). Backup copia y snapshot, propietario autorizado. Incorporar fragmento mediante procedimiento oficial (no sobrescribir reglas existentes), validar con logtest y, si el producto exige recarga, planear cambio explícito. Aquí no ejecutamos ningún cambio de servicio. Evitar mover reglas de paquete a local sin comprender orden/padres.

Logtest: /var/ossec/bin/wazuh-logtest. Usar consola de manager propia o UI de reglas, **pegar sólo líneas de fixture**. En una sesión nueva la línea de denied produce candidato, expected phase 2 JSON con lab26.event=auth y lab26.result=denied, phase3 rule100260 si no hay conflictos. La línea allowed no debería coincidir con 100260 (podrían existir otras reglas nativas, documentarlas). En sesión independiente enviar tres denied aula consecutivos en menos de60 s; 100261 candidato por frequency, timeframe y same_field. En otra sesión, dos denied aula y uno control: no debería acumular tres del mismo valor. Respetar tiempo de logtest, sesiones distintas y versión. Resultados esperados, aún NO_EJECUTADOS.

**Si fase1 OK y fase2 no:** inspeccionar formato JSON de una línea, campos y decoder. **Fase2 OK, 100260 no:** revisar nombre exacto, valor, decoded_as, orden, colisión, versión. **100260 sí, 100261 no:** comprobar sesión, valor de same_field, ventana y contadores. **Logtest sí, índice no:** no repetir reglas; verificar localfile, manager, transporte, mapping, permisos y rango.

## 6. Agente y archivo de aula

En VM agente, preparar carpeta descartable /var/log/lab26 con owner y permisos específicos del productor y lector; no dar modo 777. Diseñar desde el escritor, no relajar permisos de producción. Copiar **sólo** fixtures/wazuh-input.jsonl a app.jsonl y el EVE propio a eve.json en ese directorio. Usar [wazuh-agent-localfile.xml](../referencia/wazuh-agent-localfile.xml) como fragmento de los bloques localfile; no reemplazar ossec.conf completo. Confirmar versión y configuración efectiva de agente/grupo, validar XML, snapshot y recarga autorizada según guía. Configurar el fixture de modo que se escriba una nueva línea tras el arranque del lector (histórico inicial puede no reingresarse). Registrar tamaño/fecha/ID del evento. No pegar los logs nativos del agente en el curso.

Verificar cada eslabón mediante un marcador único. En el manager clásico alerta puede aparecer en /var/ossec/logs/alerts/alerts.json según configuración. En la VM aislada, buscar únicamente una señal con id de aula (evitar dumps):

~~~bash
jq -c 'select(.rule.id== "100260" or .rule.id==100260) | {timestamp,rule:{id:.rule.id,level:.rule.level}}' /var/ossec/logs/alerts/alerts.json
~~~

Referencia de consulta NO ejecutada; archivo puede no existir o formato cambiar. No usar sobre producción. En dashboard, rango temporal incluye evento e ingestión, patrón de alertas de versión (en 4.x habitualmente wazuh-alerts-4.x-*), filtro rule.id según tipo. Verificar ID 100260 y ausencia de 100260 para allowed, no ausencia de otras alertas. Consultar con usuario menor privilegio y revisar que otro scope no sea accesible. Documentar retraso y resultado, no screenshot con datos.
 
## 7. FIM y controles

Preparar /opt/lab26/fixtures en VM exclusivamente de aula, archivo de texto inocuo, sin secretos. Examinar fragmento [FIM](../referencia/wazuh-fim.xml). Aplicar sólo alcance limitado con aprobación, no report_changes. Después de perfil efectivo, alta de archivo (observar), cambiar contenido (observar), borrar exclusivamente archivo creado para taller (observar), comparar metadata/hash y tiempo. No afirmar quién lo modificó sólo por FIM. Al finalizar retirar perfil de aula conforme a rollback o restaurar snapshot.

SCA/vulnerabilidad requieren data/configuración e inventario de plataforma, a menudo actualizaciones y conectividad. No habilitarlos si ello requiere egress no autorizado. En piloto revisar únicamente hallazgos de VM propia, versión/fecha/política, PASS/FAIL/UNKNOWN, no acceso a hosts de clientes. No activar AR ni acciones automáticas. No confundir CVE con explotación.

## 8. Entrega y reversión

Tabla por etapa: esperado/observado/versión/hora/owner/evidencia/estado. Compare canario emisor y agente, logtest, alerta, transporte, índice y consulta. Registrar fallo si faltó etapa. Backup config y snapshot antes de cambio; restore a VM descartable en lugar de sobreescribir producción. Revocar identidad de aula cuando se retire. No conservar credenciales, copias de secretos ni logs reales. Los criterios pendientes del anexo E quedan NO_EJECUTADO hasta evidencia de plataforma.
