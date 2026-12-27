# 10 · Derechos de las personas: régimen vigente y reforma de 2027

**Objetivo:** comparar alcance y procedimiento sin aplicar un plazo futuro incorrectamente.

En el régimen de 19.628 actual, art. 12 permite solicitar información sobre datos, origen, destinatarios y propósito; rectificar datos inexactos, y pedir eliminación/bloqueo en los supuestos previstos. Los límites y reglas constan en arts. 12–15. Art. 16 regula tutela ante juez civil: si el responsable no se pronuncia dentro de dos días hábiles o deniega en los términos de la norma, existe esa vía. No describir estos dos días como plazo de entrega universal de toda exportación ni importar plazo futuro de 30 corridos. El cómputo hábil real requiere calendario y criterio aplicable, en especial días festivos; no inferirlo de lunes a viernes sin revisión.

En la reforma (inicio general 15-10-2027), arts. 4–11 amplían/ordenan acceso, rectificación, supresión, oposición, portabilidad y bloqueo, con causales y límites. El art. 8 bis aborda decisiones automatizadas. Art. 11 contempla acuse de recibo y pronunciamiento dentro de 30 días corridos siguientes al ingreso, prorrogable una vez hasta otros 30, y respuesta fundada y trazable; si deniega u omite, art. 41 regula tutela administrativa. No aplicar este régimen como si ya fuera vigente en 2026. 

| Derecho | Problema técnico típico | Diseño |
|---|---|---|
| acceso | datos dispersos y terceros | inventario, identidad, exportación protegida |
| rectificación | DB vs índice/cache | actualizar y reconciliar |
| supresión | retención y backups | decisión jurídica, tombstone y revisión |
| oposición | marketing activo | supresión de envíos/propósito |
| portabilidad (futuro) | formato y alcance | exportación estructurada donde proceda |
| bloqueo (según régimen) | dato visible aunque suspendido | uso restringido y estado |

No todo derecho implica entregar datos de otras personas que aparezcan en un documento. Tampoco borrar factura/contrato sujeto a conservación obligatoria por un click. Identifica titular, representante autorizado, scope, causales, obligaciones y resultados. Las excepciones no son automatismos de diseño. 

**Práctica:** el [L08](laboratorios/L08-derechos-plazos.md) distingue fechas y calcula objetivos de calendario solo del escenario futuro y objetivo interno actual conservador; no decide días hábiles ni tutela real. Fuente [R927](referencia/fuentes.md#r927) y [R929](referencia/fuentes.md#r929).
