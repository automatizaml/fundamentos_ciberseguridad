# Lección 26 — Recording rules, alerting rules, pending/firing y pruebas

[Índice](README.md) · [Anterior](25-sli-slo.md) · [Siguiente](27-alertmanager.md)

## Desarrollo técnico

Prometheus evalúa grupo en intervalos. Recording series derivadas. Alerting retorna vector de instancias; labels identidad; for exige condición activa período, desaparición reset pending/firing. keep_firing_for versiones compatibles prolonga firing, no sustituye no-data. Labels dinámicos de valor cambiante generan identidad nueva y reinician for; annotations para valor, labels estáticos severidad/env.
~~~yaml
- alert: AulaTargetDown
  expr: up{job="aula-api"} == 0
  for: 2m
  labels:
    severity: page
  annotations:
    summary: "Target de aula no responde"
~~~
Ausente up por target eliminado no activa, regla aparte. alerta.py una instancia: true0,30,60 hold60→pending,pending,firing; None90→NO_DATA, true120 reinicia. NO_DATA extra del modelo, no estado exacto Prometheus. Grafana dispone No Data/Error. Unit test promtool con interval, series, eval_time, exp_alerts, resets, missing, bordes/labels. Config referencia no ejecutada, verificar versión. Pruebas sin notificación real; receptor descartable. Alerta accionable con runbook/owner/severidad/cierre. Distinguir estado de alerta y recepción de aviso.

## Práctica y evidencia

- [Laboratorio 21: alerta](laboratorios/21-alerta.md) · [Código](codigo/alerta.py)
- [Laboratorio 31: watchdog](laboratorios/31-watchdog.md) · [Código](codigo/watchdog.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R723, R724, R725, R726 en el [catálogo de fuentes](../../docs/referencias.md).
