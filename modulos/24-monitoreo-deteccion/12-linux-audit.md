# Lección 12 — Auditd, autenticación, sudo y configuración

[Índice](README.md) · [Anterior](11-integridad.md) · [Siguiente](13-fim.md)

## Desarrollo técnico

Log app dice rechazo; telemetría host observa decisiones SO. Linux audit genera registros syscall/cambio/autenticación según config. Evento puede tener múltiples registros por serial/timestamp; no contarlos intentos diferentes. AUID puede conservar identidad login tras elevación; UID/EUID identidad ejecución. PIDs reciclados: boot, tiempo y proceso. No asumir /var/log/auth.log ni auditd disponible; journald/rsyslog/config varían. Observar patrones: acceso admin tras fallos, cambios política/unidades/binarios, agente desconectado. Único fallo no ataque. auth.py agrupa tenant+actor y ventana, no SSH ni intrusión. Identidad nominativa, recurso, método y origen minimizado; no argumentos procesos indiscriminados.

Audit pierde si backlog satura; revisar lost y cola, política con impacto disponibilidad. No cambiar global ni root aquí. auditctl -s/ausearch sólo staging autorizado; pueden exigir privilegios y datos sensibles. Copia remota con permisos separados. En conflicto conservar evidencia y correlacionar ticket, identidad y mantenimiento; escalar. Distinguir cambio legit vs no aprobado, actor declarado vs autenticado. Revisar que agente no tenga capacidad de editar evidencia.

## Práctica y evidencia

- [Laboratorio 10: auth](laboratorios/10-auth.md) · [Código](codigo/auth.py)
- [Laboratorio 14: windows](laboratorios/14-windows.md) · [Código](codigo/windows.py)
- [Laboratorio 09: integridad](laboratorios/09-integridad.md) · [Código](codigo/integridad.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R692, R699, R693 en el [catálogo de fuentes](../../docs/referencias.md).
