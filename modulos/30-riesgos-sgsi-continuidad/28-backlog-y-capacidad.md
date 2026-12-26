# 28 · Capacidad mínima, cola de trabajo y recuperación del atraso

**Competencia:** evaluar si un servicio técnicamente restaurado permite cumplir objetivos de negocio.

Sea llegada de solicitudes λ por hora y capacidad μ por hora. Durante interrupción completa de t horas, backlog inicial B=λt si λ constante, no se pierde ninguna solicitud y todas esperan. Al restaurar, B decrece a tasa μ−λ si μ>λ; tiempo de vaciado B/(μ−λ). Si μ≤λ, el backlog no se elimina (μ=λ lo conserva; μ<λ lo amplía). Aun con RTO cumplido, un servicio puede no entregar resultados dentro de MTPD.

## Ejemplo

Llegan 100 firmas/h. Falla 4 h → 400 pendientes. Capacidad normal 120/h ⇒ excedente 20/h ⇒ 20 h para limpiar. Una recuperación a 200/h limpia en 4 h si la demanda sigue 100. Si el MTPD de la actividad obliga a completar pendientes a 8 h desde falla, la primera estrategia falla, la segunda queda justo en límite, sin margen de validación. Si 25% era no recuperable, backlog cambia pero pérdida económica aumenta. No interpretes reducción artificial de cola como mejora del negocio.

MBCO definido como 60 solicitudes/h produce operación parcial, pero con llegadas 100 acumula 40/h. Es viable solo temporalmente, quizá si se priorizan solicitudes por criticidad. Para demanda variable, integra entradas y salidas por intervalos:
B_(t+1)=max(0,B_t+a_t−s_t).
Las transacciones perdidas, rechazadas o abandonadas deben registrar otro estado explícito, no desaparecer por truncamiento en cero. Si servicio mínimo es una tarea de nómina indivisible, modela secuencia y plazo en lugar de tasas continuas.

## Capacity planning

Relaciona datos y cómputo: recuperar un archivo DB de 120 GiB desde 30 MiB/s requiere como mínimo unos 68,3 min de transferencia (120×1024/30/60), antes de restaurar, aplicar logs y validar. Red nominal de 1 Gbps no es rendimiento medido; concurrencia y compresión cambian. Modela observaciones de staging autorizadas, no uses este cálculo como garantía.

La capacidad incluye personas: turnos, revisión doble, autorizaciones, equipos alternativos y comunicación. Con 100 contratos pendientes y 2 revisores que procesan 25/h cada uno, necesitas 2 horas de revisión si no hay nuevos documentos, aunque proceso automático restaure en 10 min.

**Práctica:** [backlog](laboratorios/L24-backlog.md). Simula recuperación 200/h vs 120/h, capacidad insuficiente e intervalos. Calcula capacidad mínima para limpiar en tiempo objetivo. Documenta supuestos sobre reintento e idempotencia.
