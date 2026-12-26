# 16 · Pérdida esperada anual (ALE), dispersión y decisiones

**Competencia:** establecer cuándo es válido el producto frecuencia × severidad y cuándo no.

Sea L=Σ X_i la pérdida anual de N eventos, donde las magnitudes X_i son independientes e idénticamente distribuidas y no dependen de N. Condicionando en N=n, E[L|N=n]=n μ, por lo que E[L]=E[N] μ. Con Poisson N de tasa λ y severidad media μ, ALE=λμ. Para Bernoulli anual, E[L]=pμ, con μ condicionada a evento. En modelos de un único evento se habla a veces de SLE y ARO; deja unidades: CLP/evento por eventos/año da CLP/año.

Si frecuencia y severidad se correlacionan (más eventos durante campaña y cada uno más grave por saturación de atención), E[Nμ(N)] no equivale a E[N]E[μ(N)]. Usa contextos o simulación condicional. Sumar esperanzas sí es lineal aun con dependencia, pero la distribución de la suma no es independiente. No sumes dos categorías de pérdidas que representan un mismo costo.

## Comparación de controles

Escenario ficticio: λ=0,6/año, media de pérdida CLP 8 M. ALE actual CLP 4,8 M/año. Un control cuesta 1,2 M/año y reduce tasa a 0,3, media a 6 M. ALE objetivo 1,8 M. Reducción de esperanza 3 M, beneficio esperado neto 1,8 M/año, si todos los supuestos aplican y no hay costos omitidos. No afirma que se ahorrará ese monto en cada año: un año sin evento tiene pérdida 0, y se incurre costo del control de todos modos. Distingue gastos de inversión, recurrentes, implementación y pérdida residual.

Si hay N Poisson y severidad de varianza σ², Var(L)=λ(σ²+μ²). Demostración por varianza total: E[Var(L|N)]=λσ² y Var(E[L|N])=λμ². Con severidad fija 8 M y λ=0,6, desviación estándar √0,6×8 M≈6,20 M. Media 4,8 M no anticipa el máximo ni cola.

## Más que media

Riesgo A con 10% de CLP 10 M y B con 1% de CLP 100 M tienen misma esperanza Bernoulli de 1 M. La capacidad de absorción puede ser completamente diferente. Un presupuesto no debe confundirse con reserva suficiente para un percentil. Lee capítulos 19–20.

**Práctica:** [ALE](laboratorios/L08-ale.md). Verifica media/varianza para severidad triangular, caso tasa cero y datos negativos. Cambia hipótesis de costo/eficacia y decide qué evidencia solicitar antes de aprobar gasto. Modelo didáctico, no valoración real ni recomendación de inversión.
