# 07 · Bases de licitud: no pedir consentimiento para todo ni inventar excepciones

**Objetivo:** documentar una justificación por finalidad y fecha. Separar hechos técnicos de la decisión jurídica.

En 2026, el art. 4 actual de Ley 19.628 distingue autorización legal o consentimiento expreso, con excepciones descritas. La reforma incorpora en arts. 12 y 13 un catálogo de fuentes de licitud: consentimiento; casos económicos/financieros/comerciales sujetos al título particular; necesidad para obligación legal; necesidad para celebración/ejecución contractual o medidas precontractuales solicitadas en los términos de la norma; interés legítimo bajo condiciones; y las demás hipótesis expresamente previstas por la disposición. Verificar cada letra en texto consolidado; no trasladar bases GDPR por analogía automática, ni aplicar art. 13 futuro en diciembre de 2026. Datos sensibles requieren régimen propio.

## Prueba de necesidad y proporcionalidad

Supón que el proveedor de firma necesita entregar un documento por correo. Pregunta: ¿hay finalidad específica? ¿qué dato necesita realmente? ¿existe alternativa menos invasiva? ¿es el tratamiento parte de ejecución requerida o un beneficio separado? ¿quién es responsable? ¿se informa? Si se pretende invocar interés legítimo futuro, explicitar fin legítimo, necesidad, afectación de derechos y mitigaciones; no basta «interés comercial». La evaluación de licitud debe quedar documentada por quien tiene competencia. Si se invoca obligación legal, citar disposición concreta y alcance, no escribir «por ley».

| Actividad | Justificación a analizar | Evidencia |
|---|---|---|
| cálculo sueldo | obligaciones laborales/previsionales revisadas | fuentes, campos |
| despacho documento | autorización/instrucción y relación pertinente | finalidad y destinatario |
| marketing | condiciones actuales y futuras por separado | fuente, preferencia, aviso |
| IA entrenamiento | finalidad nueva, posible responsable distinto | análisis y autorización |
| logs seguridad | necesidad para proteger servicio y límites | campos, retención y acceso |

El consentimiento no se sustituye por una casilla preactivada ni constituye licencia ilimitada. La firma de un contrato no equivale a aceptar entrenamiento IA o marketing. Los tratamientos pueden tener bases distintas para registros diferentes, no alternar retroactivamente por conveniencia. Si se revoca el consentimiento, analiza qué operaciones dependían de él y cuáles tienen otra base independiente válida.

## Evidencia no automatizable

Un programa puede detectar ausencia de artículo, justificación, dueño o aviso, pero no declarar una base lícita solo porque esos campos existen. El [L05](laboratorios/L05-licitud.md) devuelve HOLD ante una base futura aplicada antes de su fecha, ante actividad sensible sin revisión y ante uso no documentado. El resultado favorable se llama CANDIDATO_A_REVISIÓN. Fuente [R927](referencia/fuentes.md#r927), [R929](referencia/fuentes.md#r929).
