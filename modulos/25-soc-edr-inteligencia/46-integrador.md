# Lección 46 — Expediente final SOC: matriz, reglas, inteligencia y gate

[Índice](README.md) · [Anterior](45-tabletop.md)

## Desarrollo técnico

Entrega arquitectura ficticia con inventario, coverage, roles, queue e indicadores; flujo evento→alerta→hipótesis→caso→propuesta→retest; evidencias minimizadas, reloj, fuente/version, escalamiento y cierre revisado. Diseña dos reglas positivas/negativas y schema mapping; interpreta CTI (IOC válido, TLP, fuente/confianza, scope, revocación); prioriza vulnerabilidad por afectación, KEV+contexto, sin feed real. Documenta respuesta de alto impacto como propuesta dry-run y dependencia; control aprobación/caducidad/idempotencia y rollback. Métricas SLA, backlog, precisión/recall, unknown y salud canario. Case de Firmatraza, Deepquery u Odoo con límites y criterio de aceptación. Proporcionar decisión que cambiaría según evidencia.

Ejecuta suite y gate: 31 controles PASA_LOCAL, 33 NO_EJECUTADO, total64, PENDIENTE. Los mecanismos reales locales son SQLite, hash, temporales, normalización de fixtures; CTI/EDR/XDR/SOAR/IOC/Wazuh/vuln son modelos o preflight de referencia. No se verificó ninguna cuenta, fuente, producto, agente, KQL, STIX oficial, conexión TAXII ni respuesta real. Para cada pendiente, dueño, sandbox autorizado, datos sintéticos, fechas, evidencia positiva/negativa y rollback; no desplegar en producción. La meta no es sumar checkboxes: conocer cobertura, fallas y límites. La próxima unidad M26 profundiza implementación de SIEM, IDS/IPS, Wazuh y Suricata. M27 respuesta/forense/restauración. Revisar aprendizaje y enlaces, sin declarar módulo aprobado por autor.

## Práctica y evidencia

- [Laboratorio 32: gate](laboratorios/32-gate.md) · [Código](codigo/gate.py)
- [Laboratorio 17: cti](laboratorios/17-cti.md) · [Código](codigo/cti.py)
- [Laboratorio 29: acciones](laboratorios/29-acciones.md) · [Código](codigo/acciones.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R756, R759, R774, R760, R757 en el [catálogo de fuentes](../../docs/referencias.md).
