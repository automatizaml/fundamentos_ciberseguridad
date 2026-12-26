# Lección 25 — Calidad CTI, fuentes, confianza, corroboración y sesgos

[Índice](README.md) · [Anterior](24-indicadores.md) · [Siguiente](26-tlp.md)

## Desarrollo técnico

Confiabilidad de fuente (historial, método, autoridad) y credibilidad de dato (evidencia directa, corroboración, consistencia) son dimensiones separadas. Dos feeds que replican mismo informe no son independientes; tres coincidencias pueden ser una sola observación repetida. Confidence numérico STIX 0..100 es juicio de confianza, no probabilidad calibrada de compromiso; puede estar ausente. Marcar unknown en vez de inventar. Relevancia: activo/tecnología/versión/exposure/control, fecha y justificación. Intel de plataforma distinta puede interesante, no prioritaria. Un feed que no reporta indicador no significa benigno.

cti.py precede conflicto y scope, después freshness, source y corroboración. Es regla conservadora transparente. Si primaria+corroborada+fresh+scope, CORROBORATED; conflicto manda REVIEW, no sobrescribe. Fuente unknown→UNVERIFIED; secondary lead. Real fuente puede firmar contenido; firma no verifica exactitud. Validar schema, procedencia, derechos de compartición, límites y retención. No importar archivos arbitrarios/código de feeds ni ejecutar enlaces. Threat intelligence poisoning es riesgo de datos engañosos, bloquear por false match causa indisponibilidad. Mantener cuarentena lógica de entrada, revisión y pruebas de fixtures, no ejecutar payload. Comparar indicadores con contexto interno autorizado y warninglists; no consultar IP o dominio real desde script local.

## Práctica y evidencia

- [Laboratorio 17: cti](laboratorios/17-cti.md) · [Código](codigo/cti.py)
- [Laboratorio 22: intelstore](laboratorios/22-intelstore.md) · [Código](codigo/intelstore.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R774, R780, R759 en el [catálogo de fuentes](../../docs/referencias.md).
