# Anexo E — Protocolo de staging (NO EJECUTADO)

Usar VM desechable propia, red aislada autorizada, usuarios y datos ficticios, snapshot recuperable y consola de emergencia verificada. No ejecutar estos pasos sobre producción. No un script ni instrucciones automáticas de cambio; cada fila es un criterio verificable a diseñar, con revisión de un responsable. Pruebas de denegación se limitan a identidades y recursos de laboratorio. No se generan credenciales operativas ni se introducen secretos reales. Estado inicial PENDIENTE en cada fila.

| ID | Control | Prueba positiva | Prueba negativa / criterio de bloqueo |
|---|---|---|---|
| E01 | Inventario | Edición/versión y función documentadas | Versión/rol desconocido: bloquear |
| E02 | Consola | Recuperación autorizada ensayada | Sin consola o credencial aprobada: bloquear |
| E03 | Backup previo | Restore aislado, hash y lectura de objetos | Copia inexistente/no restaurada: bloquear |
| E04 | Ruta SSH | Sesión nueva con administrador autorizado | Identidad ficticia no autorizada rechazada |
| E05 | Huella | Verificada por canal independiente | Huella distinta no aceptada |
| E06 | sshd sintaxis | Preflight de daemon y configuración efectiva | Fixture inválido rechazado |
| E07 | sshd Match | Políticas para cada actor/origen de prueba | Contexto fuera de política rechazado |
| E08 | Root | Administración por cuenta prevista | Login root SSH no previsto rechazado |
| E09 | Password | Métodos MFA/clave previstos funcionan | Password/keyboard-interactive no previsto rechazado |
| E10 | Forwarding | Canal requerido explícitamente aprobado | Canal adicional no previsto rechazado |
| E11 | Sudo | Acción inocua permitida por rol | Acción ajena al conjunto rechazada, sin ejecutarla |
| E12 | PAM | Identidad fixture legítima aceptada | Identidad inactiva/revocada rechazada |
| E13 | Sudoers | Validación completa y permisos de fragmentos | Archivo de fixture incorrecto detectado |
| E14 | UID servicio | Proceso bajo identidad dedicada | No root sin excepción |
| E15 | DAC | Lectura/escritura legítimas en fixture | Escritura de código por runtime rechazada |
| E16 | ACL | Usuario nominal correcto, máscara efectiva | Actor no permitido rechazado |
| E17 | Traversal | Ruta legítima de estado | Acceso a carpeta de fixture sin x rechazado |
| E18 | Umask | Nuevos objetos con mode esperado | Objeto legible por otros: bloquear |
| E19 | Capabilities | Operación requerida mínima | Conjunto inesperado: revisar |
| E20 | NNP | Propiedad efectiva del proceso | Ausencia requerida: bloquear |
| E21 | Sandbox FS | Escritura solo en paths previstos | Escritura de fixture fuera de estado rechazada |
| E22 | PrivateTmp | Trabajo temporal propio | Visibilidad de fixture ajeno no prevista |
| E23 | Secretos | Credencial efímera solo al servicio | Lectura por otra identidad no autorizada denegada |
| E24 | Verificación unit | Sintaxis y versión reconocidas | Directiva o dependencia inválida detectada |
| E25 | Salud | Endpoint local sintético responde | Error resulta en alerta, no éxito |
| E26 | Restart | Recuperación ante falla inocua | Bucle de reinicio acotado y señalizado |
| E27 | Memoria | Carga pequeña permitida, presupuesto observado | Al superar umbral fixture, control y alerta según diseño |
| E28 | CPU/tareas | Latencia y concurrencia dentro de presupuesto | Degradación controlada; preservar admin |
| E29 | Timer | Job de fixture produce resultado | Solapamiento no publica copia incompleta |
| E30 | Bind | Listener de API/DB en interfaz prevista | DB no accesible desde origen público de staging |
| E31 | Firewall | Flujo explícito permitido por capa | Flujo denegado y administración preservada |
| E32 | IPv6 | Flujo IPv6 requerido | No allow residual no previsto |
| E33 | Overlay | Identidad/dispositivo autorizado | Actor prueba fuera de política no conecta |
| E34 | AppArmor | Operación de archivo fixture permitida | Acceso a fixture no permitido registrado/rechazado |
| E35 | Sysctl | Valor efectivo y persistencia concordantes | Regresión de routing/disponibilidad: rollback |
| E36 | Journal | Evento fixture visible con contexto | Ausencia de cobertura se marca, no PASS |
| E37 | Audit | Record agrupado del cambio inocuo | Estado lost/backlog fuera de criterio bloquea |
| E38 | Reloj | UTC y sincronía según precisión objetivo | Incertidumbre fuera de presupuesto |
| E39 | Parches | Aviso y paquete corregido aplicable | Desconocido o kernel sin retest: pendiente |
| E40 | Reboot | Servicio, acceso, política y backup sanos | Cualquier ruta esencial perdida: rollback |
| E41 | Restore | DB/documentos sintéticos consistentes | Referencia rota o hash distinto: falla |
| E42 | Cierre | Acta de cambios, excepción y retest | Evidencia insuficiente: gate pendiente |

42 comprobaciones propuestas, ninguna contabilizada como aprobada. Las 15 ausencias del integrador agrupan varias filas de este protocolo. Revisar versiones de Ubuntu, systemd, SSH y proveedor en cada piloto.
