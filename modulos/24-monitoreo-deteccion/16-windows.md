# Lección 16 — Eventos Windows, Security Log, Sysmon y fuentes

[Índice](README.md) · [Anterior](15-postgres.md) · [Siguiente](17-docker.md)

## Desarrollo técnico

EventID aislado no basta: provider, channel, version, record ID, host, hora y EventData. Security 4624 éxito login, 4625 fallo, con LogonType/status/substatus. 1102 limpieza Security Log, legítimo posible pero revisión. Record ID depende canal e historial; no dedup global. Sysmon telemetría configurada procesos/red/otros, no EDR que bloquea todo. windows.py tres IDs con host/registro sintético; no Windows Event Log ni LogonType/status.

Get-WinEvent -FilterHashtable con LogName, Id, StartTime, EndTime, MaxEvents limita alcance sólo host aula. Excluir mensajes y argumentos sensibles. Agente/WEF requiere confianza, suscripción y acceso, no compartir logs SMB. Softland Windows: correlacionar login admin, fallo servicio SQL, mantenimiento y copia. Integrar Linux/Windows esquema normalizado con original protegido. Host sin agente no ausencia de eventos. ID Sysmon distinto Security. Servidor antiguo verificar soporte de agente y ciclo de vida. No instalar ni recoger logs reales.

## Práctica y evidencia

- [Laboratorio 14: windows](laboratorios/14-windows.md) · [Código](codigo/windows.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R708, R709, R710, R692 en el [catálogo de fuentes](../../docs/referencias.md).
