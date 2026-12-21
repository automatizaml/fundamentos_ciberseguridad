# 25. systemd: manager, unit, estados, dependencias y drop-ins

[Índice](README.md) · [Anterior](24-sudo.md) · [Siguiente](26-systemd-sandbox.md)

### Manager y procesos

systemd administra unidades de sistema/usuario: service, socket, timer, target, mount y otros tipos. Carga unit files desde rutas según prioridad, drop-ins y unidades generadas; vendor unit no se edita si se puede administrar override apropiado. systemctl cat muestra fuentes declaradas, show propiedades cargadas, status resumen runtime/logs; no publicar config/Environment con secretos ni logs de clientes. daemon-reload vuelve a leer definiciones y dependencias, no reinicia servicio por sí solo; reload pide al servicio recargar según ExecReload/protocolo soportado, restart para y arranca según contrato. enable configura arranque por enlaces y target, start inicia, disable no necesariamente detiene. En Ubuntu SSH puede estar socket-activated; unit adecuada importa. No aplicar comandos mutadores desde fixture.

Dependencias: Requires/Wants relación de activación y fuerza; After/Before orden, no activan por sí mismas. After=network-online.target no garantiza que todos destinos funcionen ni autenticación/TLS. Servicio necesita readiness real de DB, retries y tiempos con política. Type=simple, exec, oneshot, notify etc tienen semánticas distintas; "active" no significa que API responde correctamente (healthcheck). Un oneshot puede quedar inactive tras finalizar sin error, RemainAfterExit cambia semántica. Check status y resultado apropiado.

### Laboratorio real estático

unidad.py genera unit temporal con Description, DefaultDependencies=no, Type=oneshot, ExecStart=/usr/bin/true y sandbox declarativo. Utiliza systemd-analyze verify --man=no --generators=no --recursive-errors=no ruta del archivo, systemd 257. No instala unit, no llama systemctl, no inicia ExecStart. DefaultDependencies=no en fixture reduce dependencias para verificación estática, no recomendarlo para servicio normal. Verificar_unidad.py compara unit válida y otra incompleta sin ExecStart, observa true/false, iniciado false. Sintaxis aceptada no prueba que User real exista, directivas se apliquen o que API trabaje con ellas. La prueba nativa no necesita systemd PID1 vivo.

### Diagnóstico de deployment

Cuando una unit falla, revisar versión, fuentes y overrides, propiedad cargada, unidad activa y timestamp, usuario, working directory, permisos, entorno seguro, dependencia, journal propio y exit status. Si systemd-analyze verify informa error, corrige unit en copia temporal. No ejecutar daemon-reload en host para corregir laboratorio. Validación de unidad real en staging con operador autorizado, pruebas de funcionalidad, recursos y rollback. Usar servicio de aplicación de cuenta no root.

**Pregunta:** enable y start son distintos. ¿Una unit enabled está necesariamente activa? No, estado de arranque y ejecución actual difieren.

## Práctica y comprobación

Realiza el [laboratorio 23](laboratorios/23-unidad.md) con [código original](codigo/unidad.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R481, R482, R483 en [referencias](../../docs/referencias.md).
