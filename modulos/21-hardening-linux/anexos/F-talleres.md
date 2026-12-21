# Anexo F — Ocho talleres longitudinales

Todos los talleres son entregables de diseño, cálculo y código local; sus fases de staging son propuestas, no ejecutadas. Trabaja con datos sintéticos. Usa [códigos](../README.md), resultados y plantillas; no cambies permisos ni servicios de producción.

## Taller 1. Identidad, permisos y rutas

Diseña tres cuentas simbólicas deploy, api y auditor; el código de aplicación es de deploy, grupo api, modo 0750; archivo config 0640, directorio estado de api 0700. Un fichero de salida solicita modo 0666 con umask 0027. Construye matriz r/w/x por sujeto y objeto incluyendo directorios padres. Calcula 0666 & ~0027 = 0640; si solicita 0777 para directorio, 0750. ¿Puede api borrar el archivo de configuración si no tiene w en padre? No bajo estos supuestos. ¿Puede leer configuración si el padre no permite x? No. Agrega ACL nominal rw a auditor con mask r: acceso efectivo r, no w. Ejecuta modos, umask_aula, acl y rutas_seguras; contrasta un enlace fixture rechazado. Entrega matriz, criterios y advertencias sobre root, ACL y MAC.

## Taller 2. Migración de acceso SSH sin bloqueo

Escenario: VM de staging, usuario administrador nominativo y ruta autorizada, sesión previa abierta, consola probada. El objetivo es acceso por mecanismo de clave aprobado y rechazar métodos no previstos. Dibuja cliente, host key, transporte, autenticación, PAM, Match/Include, socket activation, firewall y consola. Ejecuta ssh_claves, ssh_cliente, ssh_politica y despliegue. No uses llaves reales. Define qué comprobar en servidor efectivo según versión; separa autenticación por clave de política de contraseña/PAM y forwarding. Si la consola está ausente, gate BLOQUEADO. Si nueva sesión no funciona, plan de reversión, no cerrar sesión anterior. Acta: versión, huella validada por canal independiente (no la privada), actor esperado, 2 negativos, ventana/criterio de aborto. El canario SSH real queda pendiente.

## Taller 3. Unidad systemd para servicio documental

Diseña un unit no desplegable para API ficticia: usuario dedicado, código de despliegue solo lectura, estado limitado, NNP, conjunto de capacidades mínimo, umask, PrivateTmp y política de filesystem. No copies el perfil a producción. Define por qué necesita cada escritura y vía de red; no otorgues CAP_SYS_ADMIN. Ejecuta unidad, verificar_unidad y unidad_politica. Explica por qué un unit aceptado estáticamente no es un unit ejecutado. Dibuja cgroup y calcula para 4 GiB: reserva 1 GiB, API 1,25 GiB, worker 1,5 GiB, resto 0,25 GiB (presupuesto preliminar; revisa picos y buffer). Una cuota 150% equivale a tiempo de 1,5 CPU bajo semántica documentada, no 150% de todas las CPU. Define prueba de lectura, escritura y rechazo, salud, pérdida de dependencia, retest y rollback. No inicies unidad.

## Taller 4. Parches y reinicio planificado

Escenario: kernel distribuido con backport, release instalado diferente de kernel en ejecución, base de datos con ventana de una hora. Ejecuta versiones (dpkg real sobre cadenas sintéticas) y parches. Compara epoch y tilde, no extrapoles a CVE. Construye ficha de aviso: edición, arquitectura, paquete, versión corregida, soporte, aplicabilidad y dependencias. Diseña orden: verificación de restore, consola, canario, pruebas de salud, ventana, reboot cuando proceda, versión efectiva y retest de acceso/systemd/DB. Si se necesitan 25 min para retest y 20 min rollback, el máximo previo a criterio de aborto es 15 min de la ventana de 60. Ningún paquete instalado ni reinicio ejecutado.

## Taller 5. Auditoría y línea temporal de incidentes

Usa journal, audit_modelo y timeline. Define eventos de fixture: petición API 10:00:00Z, error 10:00:01Z, restart 10:00:02Z, nuevo boot 10:01Z. Si la incertidumbre de dos hosts es ±2 s, no declares orden exacto entre eventos separados 1 s. Agrupa SYSCALL/PATH del mismo ID en una acción; omite MESSAGE de la exportación. Si 100 eventos/s × 1 KiB, volumen ≈ 8,24 GiB/día sin compresión. Dimensiona almacenamiento con overhead, política de retención y alertas de pérdida. Separa hechos de hipótesis y evidencia no observada. Redacta informe que no incluya tokens ni documentos.

## Taller 6. Backup, consistencia y recuperación

Ejecuta integridad, respaldo y bloqueo. Demuestra dos miembros esperados restaurados, hash coincidente; analiza negativo de miembro desconocido, tamaño o tipo inválido. Para copia a las 02:00 y fallo a las 07:20, ventana potencial perdida 5 h 20 min. Si RPO es 15 min, copia diaria sola no basta. RTO 90 min con 120 GB a 80 MB/s decimales requiere ~25 min solo transferencia; distribuye restantes 65 min entre aprovisionamiento, verificación, restore, arranque y negocio. Para Odoo considera DB/filestore, para Firmatraza documento y evidencia, para Deepquery documentos/ACL/índices. Restaura solo fixtures; prueba aislada de sistema real queda pendiente.

## Taller 7. Topología SaaS de tres proyectos

Diseña tres redes lógicas: pública, datos internos, administración/recuperación; especifica flujos permitidos de proxy, backend, worker, DB, vector store y backup. Distingue capas cloud/host/contenedor y v4/v6. Ejecuta red_modelo, apparmor_modelo y capacidades. Crea matriz origen-destino-puerto-protocolo-identidad-necesidad. Define quién administra por ruta autorizada (sin eludir controles de oficina), quién despliega, quién opera backups y quién consulta logs. Para Firmatraza: datos/hashes y consistencia; Deepquery: indexación aislada y ACL; Odoo: filestore, DB y rol servicio. Lista cinco amenazas residuales y controles de aplicación que permanecen necesarios.

## Taller 8. Expediente de hardening y gate

Ejecuta baseline, despliegue e integrador. Clasifica 23 resultados locales y 15 pendientes (modelos no equivalen a controles efectivos). Completa 42 filas del protocolo E como plan, no PASS; escribe 5 criterios de fallo críticos: pérdida de consola/admin, escritura de código, ruta pública a DB, restore inválido, evidencia/monitorización perdida. Formula evidencia positiva/negativa, dueño y excepción con plazo. Presenta arquitectura, decisiones, pruebas, limitaciones y plan de revisión. Aunque el 100% de las comprobaciones locales pase, el gate de servidor queda pendiente. La revisión final debe estar a cargo del propietario autorizado.
