# Lección 35 — Sigma, detección como código y relación con ATT&CK

[Índice](README.md) · [Anterior](34-wazuh.md) · [Siguiente](36-correlacion.md)

## Desarrollo técnico

Sigma describe detección logs YAML: title, logsource, detection selections/condition, metadata, false positives. Backend pipeline mapea campos y convierte query; compilar no detectar correctamente. logsource taxonomía no sensor. Operadores, listas, modifiers, correlación específica. Regla pública licencia, fuente, cobertura/versiones; no copiar bibliotecas. Aula action=document.read AND outcome=denied. sigma.py yaml.safe_load perfil mínimo rechaza condition compleja y modifiers. No evaluador conforme ni YAML arbitrario; fixture cerrado. Denial evento, no alerta urgente por sí. Wazuh XML no Sigma YAML; traducir y testar. Prueba campo ausente.

MITRE ATT&CK estrategias/analytics y comportamiento observado ayudan cobertura. No marcar técnica cubierta por regla existente sin fuente, parser, casos positivos/negativos y salud. Define hipótesis defensiva, evidencia, contexto, dueño, versión, falsos positivos y retiro. No reproducir comportamiento ofensivo. SaaS: cambio permiso no aprobado, múltiples denegaciones y pérdida de registro. Especifica salida de detección (campos seguros), severidad, runbook y suppresión justificada. Redacta un segundo caso benigno autorizado y compara.

## Práctica y evidencia

- [Laboratorio 25: sigma](laboratorios/25-sigma.md) · [Código](codigo/sigma.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R751, R752, R692 en el [catálogo de fuentes](../../docs/referencias.md).
