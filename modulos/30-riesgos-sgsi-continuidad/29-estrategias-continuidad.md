# 29 · Estrategias de continuidad y arquitectura de recuperación

**Competencia:** seleccionar estrategia según BIA, riesgos, costo, dependencia y evidencia.

No todas las cargas necesitan recuperación automática inmediata. Una copia offline permite recuperar con tiempo, pero no continuidad inmediata. Una réplica reduce pérdida o tiempo de recuperación ante ciertos fallos, pero puede propagar corrupción, borrados o acciones indebidas. Alta disponibilidad (HA) busca sostener servicio ante fallos en componentes; disaster recovery (DR) recupera capacidades tras disrupción significativa. Continuidad de negocio incorpora operación alternativa, decisiones y personas, no solo tecnología.

| Estrategia | Qué prepara | Ventajas | Límites |
|---|---|---|---|
| backup/restore | copias y procedimiento de recuperación | costo menor, versiones históricas | tiempo y validación; acceso a copias |
| cold standby | capacidad y configuración recuperable a demanda | flexibilidad | arranque/provisión demora |
| warm standby | entorno parcial listo, datos replicados o copiados | tiempo menor | costo y divergencia |
| hot standby/failover | capacidad cercana al servicio | menor recuperación para fallas previstas | complejidad, split brain, causa común |
| operación alternativa | procedimiento manual o canal alterno autorizado | continuidad de parte del proceso | conciliación, límites, protección |

## Decidir con escenarios

Falla de disco simple: réplica puede permitir continuidad. Corrupción lógica silenciosa: réplica sincronizada podría contener el mismo daño; requiere punto anterior y verificación. Pérdida de administración cloud: un segundo servidor en la misma cuenta quizá no esté accesible. Error humano central: separa privilegios de administración/backup, evalúa mecanismo de recuperación de identidades. Desastre físico: ubicación geográfica y conectividad cambian riesgo. No todas las organizaciones pueden o deben usar multicloud: independencia real es más importante que etiquetas, y la complejidad puede elevar riesgo operativo.

En firma, integridad importa más que «seguir firmando a cualquier costo». Modo degradado puede permitir descarga de documentos ya verificados mientras bloquea operaciones de firma pendientes hasta restablecer autorización y evidencia. En nómina, puede permitir obtener exportación previa validada y preparar conciliación sin ejecutar pagos duplicados. Define operaciones permitidas y prohibidas, autoridad y finalización.

## Diseño de alternativas

1. Desde RTO/RPO/MBCO y escenarios, genera opciones.
2. Compara costos, dependencia común, condiciones no cubiertas y capacidad.
3. Diseña recuperación, retorno, reversión, trazabilidad, reconciliación.
4. Prueba en entorno autorizado representativo, no solo arquitectura dibujada.
5. Decide riesgo residual y condiciones de monitoreo.

**Práctica:** aplica tabla a tres servicios ficticios con presupuesto acotado; una opción que incumple requisito duro no se elige por ser barata. Usar [estrategias](laboratorios/L25-estrategias.md) y módulo 27 para procedimientos técnicos.
