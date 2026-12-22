# Lección 34 — Wazuh: agentes, servidor, indexer, dashboard y seguridad

[Índice](README.md) · [Anterior](33-siem.md) · [Siguiente](35-sigma.md)

## Desarrollo técnico

Wazuh agentes/fuentes, servidor análisis, indexer y dashboard. Agente recoge logs/FIM/inventario según config; servidor decodifica/evalúa reglas; indexer almacena; dashboard consulta. Host comprometido puede detener agente, permisos y drops limitan. Separar agente/gestión, certificados, enrolamiento autorizado y compatibilidad; no exponer manager/indexer/dashboard. Decoder transforma formato, rule condiciones y agrupación, nivel relevancia no confirmación. Decoder no match puede no alertar: probar positivos/negativos. Wazuh logtest local config según versión, sólo eventos sintéticos en aula. No Active Response ni cambios globales producción. FIM local hash, Wazuh incluye paths/base/meta/frecuencia; soporte Linux/Windows/capacidad.

Wazuh junto a Grafana/Prometheus/Loki: no duplicar todo stdout. SIEM auth/cambios/FIM/salud, Loki operación. Mide EPS, CPU/RAM/disk indexer, retención/disponibilidad. Flota pequeña priorizar casos alto valor, salud agente. Staging enrolamiento autorizado, regla inocua, dashboard con lector restringido; ningún Wazuh ejecutado. Vulnerabilidad/inventario puede aportar contexto pero no demuestra explotación. Cuidar el servidor manager: una regla o acceso incorrecto afecta muchas fuentes. Verificación de config y recurso antes de cualquier cambio.

## Práctica y evidencia

- [Laboratorio 11: fim](laboratorios/11-fim.md) · [Código](codigo/fim.py)
- [Laboratorio 25: sigma](laboratorios/25-sigma.md) · [Código](codigo/sigma.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R747, R748, R749, R750 en el [catálogo de fuentes](../../docs/referencias.md).
