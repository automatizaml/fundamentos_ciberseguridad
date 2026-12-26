# Lección 44 — Arquitectura gradual SOC de bajo costo: VPS, flota y plataforma gestionada

[Índice](README.md) · [Anterior](43-odoo.md) · [Siguiente](45-tabletop.md)

## Desarrollo técnico

Nivel 1: inventario y criticidad, logs/metrics M24 y casos simples; roles/canales, simulacros, backups y MFA. Nivel 2: endpoint sensor en host soportado, collector y backend segregado, Wazuh/SIEM o proveedor aprobado, revisión de licencia y capacidad. Nivel 3: XDR/CTI/SOAR según necesidad, hunting, detección como código, aprobación dual y meta-monitor. No implementar todo en mismo VPS: fallo común, CPU/IO y área de confianza. Separar storage crítico y canal avisos de host observado, limitar ingress/egress, mTLS, RBAC, retención, actualización segura. Docker host sensor no ve semántica tenant; aplicación instrumenta eventos. Prometheus/Grafana no EDR, Wazuh no garantiza vigilancia permanente. Considerar Windows/Linux/macOS compatibles según proveedor, agentes y política, prueba piloto.

~~~text
Endpoint + cloud + SaaS -> fuentes autorizadas -> pipeline M24 -> SIEM/XDR
            |                                       |
            +-- salud y canarios independientes ----+
                               |
                   SOC: casos y prioridades
                               |
                 dueños, revisión, propuestas
                               |
             recuperación y prueba; inteligencia vuelve a reglas
~~~
Dimensiona casos por persona/turno y fuentes, no sólo GB. Para pyme no prometer costo o servicio específico; evaluar capacidades, soporte, precio/licencia, retención, transferencia, privacy y planes de salida. Taller anexo G define matriz de adopción y presupuesto hipotético. Prueba local no valida ningún producto. Security de manager y roles son frontera crítica; no publicar consola. Contrato externo debe especificar quién puede actuar y quién restaura.

## Práctica y evidencia

- [Laboratorio 07: sensor](laboratorios/07-sensor.md) · [Código](codigo/sensor.py)
- [Laboratorio 01: backlog](laboratorios/01-backlog.md) · [Código](codigo/backlog.py)
- [Laboratorio 06: cobertura](laboratorios/06-cobertura.md) · [Código](codigo/cobertura.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R759, R785, R795, R757 en el [catálogo de fuentes](../../docs/referencias.md).
