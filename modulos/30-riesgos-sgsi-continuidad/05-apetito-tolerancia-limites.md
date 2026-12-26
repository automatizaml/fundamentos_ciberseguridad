# 05 · Apetito, tolerancia, capacidad y límites operacionales

**Competencia:** convertir dirección estratégica en reglas verificables sin confundir semánticas.

El apetito expresa qué tipos y magnitudes de incertidumbre la dirección está dispuesta a asumir para lograr sus objetivos. La tolerancia es una desviación o frontera operacional admitida para una decisión o métrica bien definida. Capacidad es cuánto impacto puede absorberse antes de comprometer viabilidad u obligaciones. Los términos varían entre marcos; para este libro se fija esta convención. La capacidad no se infiere del apetito. Tener recursos para absorber un daño no significa aceptarlo.

## De una frase vacía a una política

«Apetito bajo en seguridad» es casi imposible de aplicar. La siguiente política ficticia permite tomar decisiones:

| Dimensión | Límite hipotético | Qué hacer ante incumplimiento |
|---|---|---|
| Separación tenant | ningún acceso cruzado permitido; evidencia crítica requerida | HOLD y revisión |
| Nómina | operación mínima antes de fecha de cierre | activar continuidad antes de agotar margen |
| Interrupción documental | P(pérdida anual > CLP 20 M) <= 5%, modelo aprobado | escalar al dueño y dirección |
| Restauración | RTO objetivo 4 h, RPO 15 min en escenario definido | reprobar ensayo que exceda límite |
| Revisiones de excepciones | 100% vigentes, con responsable | renovar justificadamente o cerrar |

En el caso probabilístico hay que declarar período, universo, moneda, definición de pérdida, estimador, fecha y precisión. Un modelo nuevo que da 4,8% con gran incertidumbre no debe considerarse aprobación automática. Si el límite tiene igualdad inclusiva, documenta cómo tratar observaciones en frontera y ruido de estimación.

«Cero tolerancia» a accesos cruzados no significa afirmar probabilidad matemática cero; significa que no se admite como condición operativa o autorización. Un control fallido puede ser una razón de parada aunque la pérdida esperada sea pequeña. Identifica restricciones no monetizables y obligaciones cuya flexibilización requiere revisión competente.

## Relación con KRI

Una métrica de riesgo (KRI) indica exposición o proximidad a un límite. Una métrica de resultado (KPI) indica logro operativo. Ejemplo: porcentaje de backups exitosos es resultado operacional; antigüedad del último punto realmente recuperable es exposición. Una métrica puede desempeñar ambos roles según finalidad. Límites con ventanas y denominadores serán desarrollados en el capítulo 35.

**Ejercicio:** redacta tres límites, uno cualitativo estricto, uno cuantitativo y uno temporal. Indica quién decide y qué evidencia se exige. Si el límite se incumple por error de medición, ¿se oculta la señal o se escala como incertidumbre? Consulta [NIST IR 8286A Rev. 1](referencia/fuentes.md#r919).
