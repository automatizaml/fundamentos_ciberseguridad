# Lección 17 — Docker: stdout/stderr, logging drivers y salud del colector

[Índice](README.md) · [Anterior](16-windows.md) · [Siguiente](18-metricas.md)

## Desarrollo técnico

El proceso emite stdout/stderr; Docker captura según driver json-file, local, journald o remoto. Cambian almacenamiento, rotación, visibilidad y semántica. Config global nueva no necesariamente se aplica a contenedores existentes. Sin rotación, disco host puede agotarse; modo no bloqueante puede descartar al llenar buffer, bloqueante aplica backpressure. No opción sin tradeoff. No editar archivos internos daemon ni montar docker.sock por comodidad: otorga autoridad amplia. Descubrimiento con permisos específicos, revisar imagen y runtime; preferir archivo explícito sólo lectura cuando viable. docker logs con driver compatible, alcance de service aula y --since/--tail, nunca datos reales. docker stats --no-stream snapshot, no histórico.

Métricas reinicios, OOM, throttling CPU, memory/limit, IO, filesystem, red y health. Reinicio no causa: exit code, señal, kernel, health y release. ID contenedor e imagen ayudan correlación sin label por request. M22 explica Compose/cgroups. Aquí rotate real propio no prueba Docker. Staging contenedor descartable, eventos inocuos, continuidad y ausencia; sin provocar OOM ni llenar disco. Ante buffer lleno, contar drops, aislar volumen y determinar responsable; no borrar historial por resolver cuota.

## Práctica y evidencia

- [Laboratorio 04: rotacion](laboratorios/04-rotacion.md) · [Código](codigo/rotacion.py)
- [Laboratorio 20: proc](laboratorios/20-proc.md) · [Código](codigo/proc.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R703, R722, R692 en el [catálogo de fuentes](../../docs/referencias.md).
