# 37. Tiempo UTC, monotónico, sincronización y correlación

[Índice](README.md) · [Anterior](36-audit.md) · [Siguiente](38-integridad.md)

Un sistema emplea diversos relojes. El de pared representa una fecha y puede corregirse por sincronización, administración o suspensión; el monotónico representa períodos, normalmente sin retroceder dentro de un arranque. No son intercambiables. Cuando un reloj de pared retrocede 10 unidades y el monotónico avanza 60, el intervalo observado localmente es 60, no -10. El programa reproduce esta situación y rechaza comparar monotónicos de dos boots diferentes. En Linux las variantes de relojes tienen semánticas distintas ante suspensión y ajustes: para medición precisa verifica la documentación del clock elegido.

Mantén UTC en logs de infraestructura, conserva offsets al mostrar hora local y no conviertas dos veces. En Chile la zona America/Santiago tiene cambios estacionales; un evento con hora local sin offset puede resultar ambiguo. Usa fecha ISO 8601 UTC y, cuando exista, marca de tiempo original. Correlacionar máquinas exige conocer el error de reloj y retraso de ingestión; no declares precedencia causal por milisegundos si hay incertidumbre de segundos. Utiliza identificadores de solicitud, job o documento ficticio; nunca el contenido de documento como clave de correlación.

Distingue tiempo de origen, recepción y análisis. Un evento remoto recibido tarde no ocurrió al recibirse. Para un incidente con una ventana de 10:00–10:05 UTC y dos hosts con error estimado de ±2 s, dos eventos separados 1 s no ofrecen orden concluyente. Anota fuente, error estimado, boot y ausencia de métricas de sincronía. En staging observa el servicio de tiempo y el estado de sincronización; no modifiques el reloj de producción. Un indicador «sincronizado» no equivale por sí solo a exactitud contractual ni a sello de tiempo cualificado (véase módulo 12).

## Práctica y comprobación

Realiza el [laboratorio 33](laboratorios/33-timeline.md) con [código original](codigo/timeline.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R499, R503, R507 en [referencias](../../docs/referencias.md).
