# Manual de evidencia digital de aula: adquisición, preservación y análisis

[Índice](../README.md) · [Forense](../08-forense.md) · [Custodia](../12-custodia.md)

**Alcance:** archivos propios sintéticos, no sistemas vivos, discos, memoria, PII, credenciales ni capturas. La adquisición forense física/lógica nativa, exportación de proveedores y verificación legal quedan pendientes y requieren profesionales/autoridad. No se pretende una metodología probatoria certificada. NIST SP 800-86 y RFC 3227 son referencias históricas de conceptos; guías SWGDE aportan procedimientos de alto nivel. No usar rutinas capaces de extraer secretos. 

## 1. Preparar la pregunta y alcance

Ejemplo: "¿La decisión de autorización de una solicitud de documento en tenant a estaba denegada y existe prueba de acceso efectivo?" Origen app, proxy y auditoría, ventana conocida y margen de reloj. No se necesita documento, RUT, contraseña, OTP ni cuerpo de solicitud. Describir autorización, autoridad de custodia, fuentes esperadas y no disponibles, cantidad de datos, destinatario de informe, destino y retención/hold. Si surge evidencia de otro tenant, detener ampliación y pedir alcance; conservar referencias permitidas.

| Decisión | Adquisición permitida en taller | No permitido |
|---|---|---|
| Copiar artefacto | source.bin de temporal propio | dispositivo, imagen real, fichero ajeno |
| Examinar formato | LAB27IMG original en bytes | buscar datos eliminados o credenciales |
| Leer eventos | Linux texto, XML Windows y cloud JSON sintéticos | /proc, memoria, historial navegador, secretos |
| Relacionar | request_id, UTC, epoch/digest y tenant | cruzar tenants por IP o nombre |
| Exportar reporte | matriz redactada y hashes de fixture | documentos, nómina, prompts o raw logs cliente |

## 2. Evidencia original y copia

Preparar directorio temporal nuevo y permisos de aula. El siguiente uso opera sólo en objetos generados por el propio programa:
~~~bash
python3 -B -c 'from pathlib import Path; from tempfile import TemporaryDirectory; import sys; sys.path.insert(0,"codigo"); import adquisicion; d=TemporaryDirectory(); p=Path(d.name); (p/"source.bin").write_bytes(b"LAB27"); print(adquisicion.copy_fixture(p)); d.cleanup()'
~~~

La copia usa O_NOFOLLOW, fstat de archivo regular, límite y destino exclusivo, fsync de archivo. No seguir symlink, no dispositivo, no sobrescribir destino. No es herramienta de adquisición genérica: presupone directorio temporal propio sin adversario y no garantiza atomicidad del origen vivo, metadatos completos o durabilidad de entrada de directorio. En pruebas mkdir/temp es controlado; si falla, revisar sistema/versión y ruta de aula, no usar sudo. Registrar hash/tamaño de original/copia, método, versión, UTC y custodia; no publicar paths reales. Hash compara bytes, no identidad ni completitud. El resultado observado se encuentra en laboratorio adquisicion.

Imagen binaria propia:
~~~bash
python3 -B -c 'import sys; sys.path.insert(0,"codigo"); import imagen; print(imagen.parse(imagen.build([b"abc",b"de"])))'
~~~
Magic LAB27IMG, contador, longitud y offsets. El parser rechaza truncados y bytes sobrantes; no extrae imágenes/discos ni datos eliminados. Hash de cada fragmento sirve para enseñar integridad y posición original; no reconstruye historial. Si se necesita imagen real, planificar formación/instrumento, write blocking, alcance legal/privacidad, adquisición por especialista, verificación de imagen y custodia según procedimiento. No proporcionar comandos destructivos de dispositivos.

## 3. Manifest, ancla y cadena de custodia

Un manifest registra identificadores lógicos, tamaños, SHA-256 y versión de algoritmo. Comparar todos los items: missing, extra, changed. Para conjunto grande conservar digest contenedor y manifest interno, evitar confundirlos. En origen real no asumir que un hash posterior corresponde al estado anterior a adquisición. Sellar referencia en ubicación con acceso controlado por custodio diferente. HMAC de laboratorio usa clave ficticia, no identidad ni firma legal; en realidad separar claves y trazabilidad.

Plantilla de custodia: artifact_id, alcance, método/versión, sistema original (referencia no exposición), UTC, actor, acción, destino, hash, motivo, aceptación. Registrar transferencias y lectura sensible. En caso de alteración, conservar copia divergente, no modificar original ni reconstruir faltantes. Correcciones: nueva fila, referencia anterior, justificación. Hash-chain enlaza prev, seq y data; comparar head guardado en expediente confiable. Un atacante que sustituye toda cadena y head puede eludir comprobación, no es sistema trustless.

Prueba: ejecutar custodia, cambiar actor ficticio del primer registro, verificar que validate false con head original; truncar última fila (false). No modificar registros reales. Repetir manifest con archivo a alterado y b omitido, explicar diferencia.

## 4. Tiempo y fuentes

Registrar timestamp original, zona, precision, UTC calculado, received y offset/uncertainty estimados. Un evento a 09:00 -03:00 es 12:00Z, no aplicar offset fijo a todas fechas de Chile. Si NTP/boot/clock change desconocido, intervalo de incertidumbre, fuente externa cuando legítima. Chronology por UTC estable no prueba causalidad. Mismo request_id entre app/proxy sólo si generado/vinculado por origen confiable y tenant correcto. Evento allowed/denied hechos de auditoría de aplicación, no prueba extraída de paquetes TLS.

En Linux de aula, si se dispone de archivo exportado de journal por operador autorizado desde VM ficticia, inspeccionar copia con:
~~~bash
journalctl --file="$LAB27/demo.journal" --header
journalctl --file="$LAB27/demo.journal" --no-pager -u lab27.service --since "2026-12-26 12:00:00 UTC" --until "2026-12-26 12:05:00 UTC" -o json
~~~
Estas consultas de journal nativo **no se ejecutaron**, no se suministra demo.journal. No leer journal real/host, no vacuum ni modificar settings. La opción --file apunta a archivo propio explícito. La exportación de producción requiere autorización y minimización. systemd/format y timezone se verifican por versión. El fixture linux.txt es formato cerrado de aula, no journal.

Windows: si hay archivo EVTX exportado desde VM ficticia autorizada y ruta de aula, verificar hash del archivo, luego lectura:
~~~powershell
Get-FileHash -Algorithm SHA256 -Path "$env:TEMP\lab27\demo.evtx"
Get-WinEvent -Path "$env:TEMP\lab27\demo.evtx" -MaxEvents 20 | Select-Object TimeCreated, Id, ProviderName, RecordId
wevtutil qe "$env:TEMP\lab27\demo.evtx" /lf:true /c:20 /f:xml
~~~
No ejecutado (sin Windows/EVTX). No consultar canales Security del equipo real, ni extraer memoria/secretos. Registro del proveedor/EventID/canal/boot/RecordId y hora contextual. El XML de aula es sintético EventID90027, no EVTX. Cloud: no comandos a proveedores. Exportación por rol autorizado de cuenta/scope/ventana y referencia de operación, metadata y versión de API; no descargar snapshot o logs de tercero. Comparar con ticket y auditoría app, desconocidos explícitos.

## 5. Analizar, reportar y preservar

Ejecutar integrador y revisar reconciliación 9=5+1+1+2. Proyectar sólo campos de aula. Timeline conserva primer registro y conflicto por hash, no inventa versión ganadora. La consulta de correlación no asume causalidad. Construir tabla por hecho: hora/intervalo, tenant, asset, source, event_id, evidencia, interpretación y alternativa. Si origen no verificado, marcar confidence. No presentar log de red como autorización documento. Adjuntar sólo digest y referencia al archivo de trabajo autorizado; no exponer evidencia privada en informe. Diferenciar evidencia inaccesible, no recogida, faltante y corrupta. Mantener expediente, retención/hold, acceso mínimo y bitácora. Eliminar sólo copias de aula propias mediante cierre del temporal/VM; evidencia real requiere política y autorización. Resultado forense técnico no garantiza admisibilidad ni prueba autoría jurídica.
