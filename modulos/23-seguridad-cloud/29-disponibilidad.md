# Lección 29 — SLA, SLO, SLI, presupuestos de error y dependencias

[Índice](README.md) · [Anterior](28-drift.md) · [Siguiente](30-zonas.md)

SLI es indicador medido (proporción solicitudes válidas exitosas, latencia p95, frescura del backup); SLO objetivo de confiabilidad interno/servicio; SLA compromiso contractual con definiciones/exclusiones/remedios. Disponibilidad del proveedor de VM no equivale a disponibilidad de la API. Si SLO 99,9% medido por minutos de un mes de 30 días, error budget=(1-0,999)×43.200=43,2 min, no 43 min para cada subcomponente. Si mide solicitudes y no tiempo, presupuesto es fracción de solicitudes válidas, no minutos. Define qué es fallo, ventana, exclusión de mantenimiento, punto de observación y cobertura. No manipules métrica excluyendo fallas reales sin criterio acordado.

En serie, si API y DB independientes y ambas 99,9%, A_sistema=0,999²=0,998001 (~99,8001%). Si dos réplicas independientes al 99% bastan una disponible y failover perfecto, A=1-(0,01²)=99,99%. Estos supuestos son fuertes: suelen compartir red, control plane, región, proveedor, DNS/DB y errores de software; failover tarda y no siempre funciona. Un SLA contractual no se multiplica como probabilidad sin modelo estadístico. El script calcula ejemplos aritméticos, no estimación empírica de proveedor. La disponibilidad real exige medir desde perspectiva cliente y verificar dependencia.

Para 1000 firmas/día, el SLI puede ser proporción de operaciones finalizadas coherentemente antes de plazo, no TCP abierto; una firma "éxito" sin evento o documento consistente falla contrato. Para RAG respuestas con ACL correcta y calidad/latencia, no sólo 200. Define error budget para release: si consumo inaceptable, prioriza estabilidad y cambios con retest, no bloquear parches críticos automáticamente sin revisión de riesgo.

## Práctica y evidencia

- [Laboratorio 26: disponibilidad](laboratorios/26-disponibilidad.md) · [Código](codigo/disponibilidad.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R669, R670, R671 en el [catálogo de fuentes](../../docs/referencias.md).
