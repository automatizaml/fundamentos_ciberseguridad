# 45 · NIST CSF 2.0, perfiles, tiers y conexión con ERM

**Competencia:** utilizar taxonomías para gestionar y comunicar sin convertirlas en certificación o puntuación universal.

CSF 2.0 organiza resultados de seguridad en funciones Govern, Identify, Protect, Detect, Respond, Recover. No son pasos lineales ni controles prescriptivos; la gobernanza informa las otras y todas se retroalimentan. Los resultados pueden mapearse a procesos, evidencia y riesgos. Un Current Profile describe resultados actuales según evidencia; un Target Profile resultados deseados priorizados por objetivos y contexto. La diferencia orienta plan de acción. Los Tiers describen características del rigor de prácticas de gobierno/gestión; no son una escala de nota certificable ni implican que todo deba alcanzar máximo.

## Mapeo de ejemplo (sin equivalencia formal)

| Función | Pregunta | Caso original | Capítulo/resultado |
|---|---|---|---|
| Govern | ¿quién decide? | apetito y terceros | 04–05,36 |
| Identify | ¿qué debe protegerse? | inventario y escenarios | 07–12 |
| Protect | ¿cómo prevenir? | roles y separación | módulos 18–22 |
| Detect | ¿cómo conocer falla? | señales con cobertura | módulos 24–26 |
| Respond | ¿qué hacemos al detectar? | decisiones, contención segura | 27 del curso |
| Recover | ¿cómo recuperar actividad? | BIA, RTO/RPO, prueba | 25–34 |

Un mapeo SGSI↔CSF es relación útil para reportar, no equivalencia normativa uno-a-uno ni acreditación. Evita afirmar que un control satisface todo resultado solo por proximidad conceptual; indica alcance y evidencia.

## ERM y registros multiescala

Los registros de ciberseguridad pueden integrarse a registro de riesgos empresarial. El directorio necesita perspectiva sobre objetivos, cartera, concentración, tolerancia y decisiones, no lista de CVE. IR 8286 Rev.1 y series A/B/C/D desarrollan identificación, priorización, integración y BIA. Traduce riesgo técnico a escenario y efecto, normaliza unidades, horizonte y categorías, conserva origen, dependencias y nivel de agregación. No promediar scores ordinales. Reportar incertidumbre de escenario y cartera.

Ejemplo: múltiples sistemas comparten correo: se integra exposición en un riesgo de proveedor más impactos por proceso, evita duplicar costos y mantiene dueños. Si riesgo de integridad tiene restricción no monetaria, aparece como bandera crítica aparte de estimación ALE de cartera.

**Práctica:** construye Current/Target con seis resultados originales por función y evidencia requerida, no una lista copiada. Selecciona 3 brechas y argumenta prioridad. Fuentes [NIST CSF](referencia/fuentes.md#r916), [IR 8286](referencia/fuentes.md#r918) y [8286C](referencia/fuentes.md#r921).
