# Lección 07 — SLA de atención, SLO de detección, MTTD, MTTA, MTTR y sesgos

[Índice](README.md) · [Anterior](06-cola.md) · [Siguiente](08-capacidad.md)

## Desarrollo técnico

Define hitos: T0 ocurrencia estimada, Td detección, Tn notificación, Ta reconocimiento, Tc contención verificada, Tr restauración, Tclose cierre. MTTD media(Td−T0) en casos detectados con T0 estimable; MTTA definir desde detección o aviso y declarar; MTTR ambiguo (respond, repair, recover), usar nombres y fórmula. Si no detectadas, media sesgada; no asignar cero ni excluir silenciosamente. Medianas, p90/p95 y número de casos/unknown. SLA contrato vs SLO objetivo; no usar media de episodio para prometer atención 24/7. Para cámaras o servidores no críticos y servicios documentales ajustar según impacto.

Ejemplo: T0=0,Td=12,Ta=17,Tc=42 ⇒ detección12min, ack5 desde detección, contención30 desde detección o42 desde ocurrencia; ambas válidas si denominadores definidos. sla.py percentil nearest-rank de [2,3,5,50] p95=50; N pequeño no estima cola estable. Un caso sin timestamp estimado es unknown, no 0. Métricas operacionales: coverage fuentes, backlog por prioridad y oldest age, false positives por episodio, tasa de alertas reconocidas, recidiva y tiempo de recuperación. Si velocidad cierre sube y reaperturas también, investigar calidad. Comparar periodos con mezcla de prioridades y cohortes. Gate local se mantiene pendiente aunque SLA modelo correcto.

## Práctica y evidencia

- [Laboratorio 05: sla](laboratorios/05-sla.md) · [Código](codigo/sla.py)
- [Laboratorio 26: medicion](laboratorios/26-medicion.md) · [Código](codigo/medicion.py)
- [Laboratorio 01: backlog](laboratorios/01-backlog.md) · [Código](codigo/backlog.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R759, R756, R757 en el [catálogo de fuentes](../../docs/referencias.md).
