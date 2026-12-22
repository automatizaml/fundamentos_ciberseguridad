# Lección 02 — Arquitecturas de observabilidad de un VPS a múltiples servidores

[Índice](README.md) · [Anterior](01-observabilidad.md) · [Siguiente](03-eventos.md)

## Desarrollo técnico

Un despliegue inicial puede tener apps bajo Compose y un colector separado. Proxy y servicios escriben eventos estructurados; agente lee sólo fuentes autorizadas; Prometheus recopila métricas de endpoints privados; Loki recibe eventos minimizados; Grafana consulta ambas capas. SIEM consume señales de seguridad de semántica estable. Evita mandar indiscriminadamente el mismo dato a cinco backends: aumenta consumo, superficie y retención.

~~~text
cliente -> proxy -> aplicación -> DB
              |         |         |
              logs      metrics   audit agregado
                 -> agente/cola -> storage de logs -> consulta
                  Prometheus <- exporters privados
                  reglas -> Alertmanager -> canal supervisado
                  SIEM <- eventos de seguridad normalizados
                  control externo -> sonda / heartbeat / evidencia
~~~

En un VPS, pérdida de disco, kernel, cuenta o alimentación elimina aplicación y monitor simultáneamente. El salto razonable no exige complejo clúster: separa evidencia crítica, canal de alarma y backups en otro dominio de fallo. En dos VPS, si el enlace falla, buffer local acotado permite replay. Un segundo contenedor en mismo host no es segunda instancia independiente. Para tercer nivel, colectores redundantes, storage externo, mTLS, identidades por servicio, cuotas y separación operator/reader. Identifica autenticación de colector, validación de origen, quién cambia reglas y reconstrucción de configuración. Proxy autenticado y red no sustituyen autorización en consultas ni límites. Diseña dependencias y verifica pérdida del colector sin perder posibilidad de detectar esa pérdida.

## Práctica y evidencia

- [Laboratorio 01: pipeline](laboratorios/01-pipeline.md) · [Código](codigo/pipeline.py)
- [Laboratorio 07: spool](laboratorios/07-spool.md) · [Código](codigo/spool.py)
- [Laboratorio 31: watchdog](laboratorios/31-watchdog.md) · [Código](codigo/watchdog.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R692, R694, R719, R731, R747 en el [catálogo de fuentes](../../docs/referencias.md).
