# 12 · Severidad técnica, explotabilidad y priorización empresarial

**Competencia:** conectar vulnerabilidades y hallazgos con escenarios sin confundir indicadores.

Los módulos 14–16 describen exposición, CVE, CVSS, EPSS, KEV y validación. CVSS caracteriza severidad técnica en un marco definido. No es probabilidad anual de pérdida ni una cifra monetaria. EPSS aproxima probabilidad de explotación observada en un horizonte específico bajo su metodología; no es probabilidad de impacto en tu servicio. Un catálogo de explotación conocida es señal de relevancia, no evidencia de compromiso de tu entorno. Los indicadores pueden ayudar a ordenar investigación.

## De alerta a decisión

1. Comprueba inventario y versión efectivamente desplegada.
2. Evalúa aplicabilidad, exposición y condiciones de alcance sin ensayos no autorizados.
3. Identifica escenario, activos y objetivos potencialmente afectados.
4. Considera controles compensatorios con evidencia y límites.
5. Evalúa prioridad según criterio de organización, urgencia y costo de demora.
6. Define tratamiento, dueño, prueba y plazo. Registra desconocidos.

Ejemplo ficticio: alerta A con severidad 9,8 sobre componente que no está presente y evidencia de inventario reciente; alerta B con severidad 6,5 sobre componente de autorización accesible que afecta aislamiento crítico. A queda no aplicable solo si evidencia suficiente y se vigila cambio de versión; B puede requerir HOLD por criterio de separación. Una excepción de A que vence al desplegar una nueva imagen debe revisarse antes del cambio.

## Priorización sin pseudoexactitud

No calcules CVSS×EPSS×criticidad para luego interpretar resultado como CLP o probabilidad. El producto combina unidades incompatibles y puede dar ranking arbitrario. Si quieres un índice de triage interno, define explícitamente propósito, escalas y validación retrospectiva, sin magnitud física. Prefiere reglas de decisión transparentes: criticidad no negociable; evidencia de exposición; urgencia legal/contractual validada; incertidumbre; luego priorización más granular.

Un riesgo puede ser material incluso sin vulnerabilidad conocida (falla eléctrica, indisponibilidad de proveedor, error de proceso humano). Y una vulnerabilidad puede requerir tratamiento aunque aún no cuentes con estimación monetaria.

**Práctica:** crea dos entradas en [registro](plantillas/04-riesgos.csv) con un hallazgo de aula, una alerta no aplicable y un riesgo por dependencia humana. Indica qué fuente permite pasar de posible a confirmado; no hagas búsquedas sobre activos reales. Consulta [NIST SP 800-30](referencia/fuentes.md#r917).
