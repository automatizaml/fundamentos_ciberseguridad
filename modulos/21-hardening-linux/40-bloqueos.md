# 40. Bloqueos, concurrencia de tareas y jobs de mantenimiento

[Índice](README.md) · [Anterior](39-restore.md) · [Siguiente](41-verify-unit.md)

Los jobs programados pueden coincidir: un respaldo lento continúa cuando llega el siguiente, otro proceso lee el manifiesto mientras se publica, o dos procesos compiten por una cuota. Un `flock` exclusivo advisory es un acuerdo entre procesos cooperantes; no impide que un proceso que ignora el lock acceda al archivo. El lock se vincula a una descripción abierta del archivo, no al texto del nombre; cerrar o reutilizar descriptores requiere comprender vida útil. No borres un archivo de lock activo para «liberarlo», pues otros procesos podrían terminar usando otro inode.

La práctica abre dos descriptores independientes al mismo archivo temporal en un proceso. El primero adquiere un lock exclusivo, el segundo intento no bloqueante retorna conflicto y después de liberar el primero se acepta. Demuestra el mecanismo real local; no prueba locks distribuidos, NFS, cluster ni transacciones de PostgreSQL. Si un job puede durar 20 min y el intervalo es 15 min, define explícitamente colas, skip con alerta, exclusión o nueva programación. El lock no registra éxito: el job debe tener un resultado final verificable.

Para un respaldo de Firmatraza, no conviene que dos instancias con el mismo destino escriban archivos homónimos. Coordina exclusión y publicación atómica, utiliza archivos de staging y observa la validez y edad de la última copia completa. Para datos de negocio multiinstancia, prefiere coordinación transaccional o mecanismo distribuido con semántica documentada y fencing cuando sea necesario. No extrapoles `flock` a máquinas distintas sin un diseño.

## Práctica y comprobación

Realiza el [laboratorio 36](laboratorios/36-bloqueo.md) con [código original](codigo/bloqueo.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R454, R487, R452 en [referencias](../../docs/referencias.md).
