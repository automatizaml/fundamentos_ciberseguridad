# Lección 32 — CVSS v4, EPSS, riesgo contextual y decisiones sin confundir métricas

[Índice](README.md) · [Anterior](31-kev.md) · [Siguiente](33-retrohunt.md)

## Desarrollo técnico

CVSS v4.0 expresa severidad técnica bajo métricas Base y opcionales Threat/Environmental/Supplemental; no probabilidad de explotación, ni impacto negocio monetario. EPSS = estimación probabilística de explotación de vulnerabilidad en población definida/próximos 30 días, actualizada según modelo; percentile ranking no probabilidad. KEV indica evidencia conocida, no frecuencia. Ninguno por sí decide SLA. Agregar por activo y escenario; no multiplicar CVSS×EPSS como pérdida esperada sin modelo dimensional válido. CVSS 9.8 no equivale 98%; EPSS .02 no 2% de compromiso de tu host. Si modelo cambia, conservar fecha/version y comparar con contexto.

Ejemplo ficticio: V-A CVSS6, EPSS.02, KEV sí y app afectada expuesta; V-B CVSS9, EPSS.5, afecta componente interno crítico; V-C CVSS10, afectación desconocida. Priorizar verificación y atención por exposición y criticidad, no ranking por CVSS solo. vuln.py no consulta bases, umbrales son heurística revisable, no recomendación estándar. Usar columnas: id ficticio, evidencia de afectación, version fuente, exposure, KEV, CVSS/vector, EPSS/date, criticidad, controles, remedio, responsable y retest. Para Deepquery dependencia IA, no divulgar datos prompts; para Odoo DB, probar backup y compatibilidad de app. Reportar incertidumbre; no retrasar situación crítica sólo porque EPSS bajo.

## Práctica y evidencia

- [Laboratorio 23: vuln](laboratorios/23-vuln.md) · [Código](codigo/vuln.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R777, R778, R779 en el [catálogo de fuentes](../../docs/referencias.md).
