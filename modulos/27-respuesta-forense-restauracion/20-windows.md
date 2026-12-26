# 20. Eventos Windows y límites del XML de aula

[Índice](README.md) · [Código relacionado](codigo/windows_fixture.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Windows Event Log organiza registros por canales/proveedores, EventID (semántica por proveedor), EventRecordID (secuencia contextual), nivel, hora, datos y metadata. EventID aislado no identifica un fenómeno global; mismo número distinto proveedor. Registro puede rotar, borrarse bajo acción autorizada o no estar habilitado. En endpoint Windows propio, equipo autorizado exporta sólo eventos de alcance aprobado y protege evidencia. No extraer credenciales, registro de secretos, memoria, navegador ni datos de usuario. En sandbox, leer un EVTX previamente exportado de VM ficticia mediante Get-WinEvent -Path y filtro, nunca sobre PC de empleado sin permiso. No se dispone Windows/EVTX en entorno.

Fixture XML usa namespace de Windows Event, EventID ficticio 90027, EventRecordID42 y Channel Lab27, no evento real ni mapeo de seguridad. Parser rechaza DTD/profile grande y namespace incorrecto, extrae campos básicos. No afirma validación EVTX ni comportamiento completo XML hostil. Positivo XML válido; negativo DTD o elemento ausente. No convertir evento de cambio de contraseña/administración en atribución sin identidad y fuente verificadas.

Softland (data SQL) puede ejecutarse en Windows Server de versión antigua; el curso no evalúa tu servidor. Antes de intervención: inventario, versión, soporte, backup y staging aislado. Forense de entorno legacy exige cuidado extra porque herramientas nuevas no siempre compatibles. En entorno real, evidencias autorizadas se correlacionan con acciones DBA, logs de servicio y tickets, con timestamps UTC.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con windows_fixture.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
- R860 — [Microsoft Get-WinEvent](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.diagnostics/get-winevent). Lectura de canales/archivos de aula; docs dinámica.
- R861 — [Microsoft wevtutil](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/wevtutil). Gestión de canales, sólo ejemplos de lectura de fixture.
