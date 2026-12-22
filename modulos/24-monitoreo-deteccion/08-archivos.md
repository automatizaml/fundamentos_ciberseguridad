# Lección 08 — Rotación de logs, inodos, copytruncate, offsets y backpressure

[Índice](README.md) · [Anterior](07-privacidad.md) · [Siguiente](09-entrega.md)

## Desarrollo técnico

Ruta referencia inode; descriptor abierto conserva archivo aunque renombrado. Al renombrar app.log a app.log.1 y crear nuevo app.log, lector que sólo mira ruta pierde mensajes aún escritos en descriptor antiguo; uno que sólo sigue inode no sigue nuevo. Experimento crea y renombra propio archivo, abre otro con mismo nombre y demuestra lectura del segundo registro del descriptor viejo; compara inodes. copytruncate copia luego trunca mismo archivo; ventana entre copia/truncado puede perder/duplicar. Si productor soporta reopen, rename/create + reopen suele preferible; prueba permisos/owner. Comprimir generaciones cerradas. Colector conserva cursor (identidad, offset, generación), valida truncado y evita symlinks no autorizados.

2.000 eps × 500 bytes = 1MB/s decimal, 86,4GB/día sin comprimir. Disco limitado requiere cuotas, prioridad, compresión y disposición. Si destino no disponible, bloquear, buffer, degradar o descartar, cada opción tiene consecuencias. No sacrificar auditoría crítica silenciosamente; medir dropped, cola y retrasos. logrotate -d sólo config aula como preflight, no ejecutar real ni forzar rotación host. Prueba control negativo archivo nuevo/offset antiguo.

## Práctica y evidencia

- [Laboratorio 04: rotacion](laboratorios/04-rotacion.md) · [Código](codigo/rotacion.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R692, R703, R739 en el [catálogo de fuentes](../../docs/referencias.md).
