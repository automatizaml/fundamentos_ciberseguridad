# Anexo D — Recetas de diagnóstico por síntoma

**Guía de decisión no ejecutada sobre un host.** Aplicar exclusivamente a recursos de laboratorio autorizados. Consultas del [catálogo C](C-consultas-linux.md); las recetas no autorizan cambios. Registrar evidencia mínima, alcance, versión y resultado negativo.

## Identidad

| ID | Síntoma | Diagnóstico | Criterio/decisión |
|---:|---|---|---|
| D01 | Confusión entre rol Linux y DB | Separar UID, rol PostgreSQL y tenant | Matriz de vínculos; no equiparar UID con usuario de negocio |
| D02 | Grupo de servicio incorrecto | id propio y configuración User/Group de unidad | Contrastar con permisos y grupos suplementarios declarados |
| D03 | Cuenta de emergencia sin acceso probado | Revisión de owner, consola y ejercicio de staging | Bloquear el cambio si no existe ruta alternativa |
| D04 | Cuenta compartida | Inventario nominativo, registro de sudo y owner | Plan de transición con revocación y retest |
| D05 | Usuario de sistema con shell | Verificar finalidad, servicio y procedimientos de emergencia | Excepción documentada o cambio autorizado |
| D06 | Usuario sin shell requiere job | Determinar ejecución por servicio vs login | No habilitar login innecesario |

## Permisos

| ID | Síntoma | Diagnóstico | Criterio/decisión |
|---:|---|---|---|
| D07 | Archivo 0640, deseo de lectura por app | Calcular dueño/grupo/otros y componentes de ruta | Probar lectura y rechazo en fixture |
| D08 | Archivo legible, directorio no transitable | namei fixture y permisos x en padres | No aplicar chmod global |
| D09 | Puede borrar archivo no escribible | Analizar w+x del directorio y sticky | Diferencia modificación del dato y nombre |
| D10 | ACL nominal rw, efectiva r | Revisar máscara ACL y clase de grupo | Recalcular después de cambios |
| D11 | Herencia discrepante | Default ACL del padre, modo solicitado y umask | Prueba de nueva creación en fixture |
| D12 | umask 077, archivo 0755 | Mode solicitado y clase de bits, archivo existente | Umask no cambia objetos preexistentes |
| D13 | Symlink inesperado | Apertura por descriptor y regularidad en fixture | No confiar en realpath seguido de open |
| D14 | Archivo sustituido durante lectura | Contrastar inode y descriptor | Diseñar publicación atómica y verificación |
| D15 | Metadatos cambian tras reemplazo | Comparar stat, propietario, ACL y mode | Aceptar solamente con oráculo explícito |
| D16 | Dos jobs escriben simultáneo | Prueba flock propia y plan de coordinación | No borrar lock en uso; no confundir con distributed lock |

## Proceso

| ID | Síntoma | Diagnóstico | Criterio/decisión |
|---:|---|---|---|
| D17 | UID correcto pero syscall denegada | Cruzar DAC, MAC, capacidades y sandbox | Identificar capa y mínima necesidad |
| D18 | CapEff cero, servicio falla | Verificar binding, operaciones y arquitectura | Diseñar sin capacidad innecesaria |
| D19 | BoundingSet muy amplio | Revisar conjunto mínimo y estado efectivo | Excepción por tarea, no nombre de servicio |
| D20 | NoNewPrivileges activado | Verificar que no adquiere nuevos privilegios; revisar existentes | NNP no equivale a sandbox completo |
| D21 | Seccomp conteo positivo | Comprobar política y prueba específica autorizada | No inferir que toda syscall peligrosa está bloqueada |
| D22 | fd agotados | Comparar soft/hard, uso, pool y carga | Presupuesto y retest de carga propia |
| D23 | OOM en servicio | MemoryMax, MemoryHigh y eventos cgroup | Distinguir presión de límite; canario medido |
| D24 | Cuota CPU y latencia | Contrastar throttling y tiempo de respuesta | No usar CPU% global como prueba |
| D25 | TasksMax alcanza techo | Medir hilos y colas; diferenciar workers | Presupuesto de concurrencia correcto |

## Mount/kernel

| ID | Síntoma | Diagnóstico | Criterio/decisión |
|---:|---|---|---|
| D26 | noexec activo | Distinguir ejecución directa de lectura por intérprete | No usar noexec como único bloqueo |
| D27 | nosuid activo | Revisar qué comportamiento se quiere impedir | No equivale a eliminación de root |
| D28 | Read-only y error al escribir | findmnt, directorio de estado y sandbox | Excepción mínima explícita |
| D29 | sysctl escrito en drop-in pero efectivo distinto | Orden y plataforma; consultar solo valor | No ejecutar --system a ciegas |
| D30 | IPv6 forwarding inesperado | Rol de máquina y routing previsto | No deshabilitar IPv6 indiscriminadamente |
| D31 | Disco libre, no crea archivo | df -i, cuotas, permisos y MAC | Diferenciar ENOSPC, EDQUOT, EACCES |

## SSH

| ID | Síntoma | Diagnóstico | Criterio/decisión |
|---:|---|---|---|
| D32 | Huella de host cambió | Contrastar por canal independiente autorizado | No quitar comprobación de huella |
| D33 | Clave cliente existe pero auth falla | Identidad, política efectiva, permisos y caducidad | No imprimir clave privada |
| D34 | Config cliente tiene Host * contradictorio | ssh -G sobre fixture | Comprobar primera asignación en contexto |
| D35 | Config de sshd tiene Include | Validación de edición y contexto Match en staging | Comprobar política por caso |
| D36 | Servicio escucha distinto de lo esperado | Socket activation y listener | Validar la ruta prevista desde entorno autorizado |
| D37 | Nueva sesión no abre tras cambio | Mantener ruta previa, consola y abortar | Rollback autorizado y retest |
| D38 | Contraseña desactivada pero otro método permitido | Distinguir keyboard-interactive/PAM y AuthenticationMethods | Política efectiva, prueba negativa |
| D39 | Forwarding innecesario | Revisión de canales requeridos en servicio | Prueba negativa de canal en staging, no conexión externa |
| D40 | Tailscale bloqueado en oficina | Diagnóstico con TI y política de red | Usar alternativa aprobada, no evasión |

## sudo

| ID | Síntoma | Diagnóstico | Criterio/decisión |
|---:|---|---|---|
| D41 | Comando exacto en papel, argumentos amplios | Evaluar identidad, ruta y parámetros | Lista restringida, revisión de interpretable |
| D42 | NOPASSWD para tarea repetida | Examinar runner dedicado, inputs y propietario | Excepción justificada y auditoría |
| D43 | visudo -c correcto | Comprobar política y ejecución de fixture por identidad | Sintaxis no autorización semántica |
| D44 | Permite ejecutar editor | Reevaluar necesidad y funciones auxiliares | Delegar herramienta estrecha, no entorno de edición general |

## systemd

| ID | Síntoma | Diagnóstico | Criterio/decisión |
|---:|---|---|---|
| D45 | Unit aparece active pero HTTP falla | Estado, listener y salud de API fixture | No declarar servicio saludable por active |
| D46 | Verificación estática aceptada | Probar runtime y negativo en VM | No ejecutar cambios por retorno 0 solo |
| D47 | Drop-in parece no aplicado | FragmentPath/DropInPaths y estado efectivo | Revisión del propietario antes de activar |
| D48 | PrivateTmp rompe intercambio | Determinar necesidad real entre servicios | Canal explícito con permisos mínimos |
| D49 | ProtectHome bloquea dependencia | Ubicar artefacto explícito en ruta aprobada | No abrir todo home |
| D50 | Servicio puede escribir su código | Separar deploy y runtime | Comprobar escritura rechazada |
| D51 | Secrets en Environment | Rediseñar distribución y rotación | No imprimir ni listar entorno |
| D52 | Restart loop | Estado y eventos repetidos; límites de reinicio | No relajar StartLimit sin investigar |
| D53 | Timer disparó pero no backup | Verificar resultado y edad de restaurable | Alerta basada en éxito, no disparo |

## Red

| ID | Síntoma | Diagnóstico | Criterio/decisión |
|---:|---|---|---|
| D54 | 443 abierto, API inaccesible | DNS, listener, proxy, salud, ACL | Diagnóstico por capa |
| D55 | DB escucha 0.0.0.0 | Evaluar necesidad binding y capas de filtrado | Prueba autorizada de rechazo externo |
| D56 | IPv4 filtrado, v6 no revisado | Política equivalente por familia | Incluir ambos en matriz |
| D57 | Firewall proveedor permite, host niega | Reconstruir ambos controles y rutas | No abrir globalmente |
| D58 | Regla nueva corta SSH | Consola y retest antes de cierre | Seguir plan de aborto |

## MAC

| ID | Síntoma | Diagnóstico | Criterio/decisión |
|---:|---|---|---|
| D59 | Perfil AppArmor complain | Distinguir observar y aplicar | Ensayar transición con negativos en VM |
| D60 | Denegación AppArmor legítima | Objeto, operación y perfil | Excepción mínima, no desactivar todo |

## Parches

| ID | Síntoma | Diagnóstico | Criterio/decisión |
|---:|---|---|---|
| D61 | Versión upstream antigua | Consultar versión distro, aviso y backport | No diagnosticar por banner |
| D62 | Cache apt desactualizada | Registrar antigüedad y origen | Consulta autorizada de actualización posterior |
| D63 | Kernel instalado diferente al ejecutado | Comparar release y ventana reboot | Retest tras arranque y consola |
| D64 | Actualizar rompe dependencia | Plan rollback con datos, no solo paquete | Canario y compatibilidad |

## Logs

| ID | Síntoma | Diagnóstico | Criterio/decisión |
|---:|---|---|---|
| D65 | Error 502 sin journal de unidad | Verificar cobertura, persistencia y filtros | Marcar no observado, no sin fallos |
| D66 | Eventos repetidos en distintos records | Agrupar audit por identificador | Contar eventos, no líneas |
| D67 | Salto del reloj | UTC vs monotónico y boot | Delimitar incertidumbre |
| D68 | Journal sin persistencia | Comprobar política y prueba reboot | No afirmar recuperación histórica |
| D69 | Alto volumen de auditoría | Tasa, backlog, espacio y lost | Acotar regla por objetivo |
| D70 | mensaje con token | Restringir evidencia y activar rotación controlada | No copiar ni exportar valor |
| D71 | df distinto de du | Hipótesis inode abierto/espacio reservado | Diagnóstico autorizado sin matar procesos |

## Recuperación

| ID | Síntoma | Diagnóstico | Criterio/decisión |
|---:|---|---|---|
| D72 | Backup existe, restore no probado | Restaurar fixtures y reconciliar hashes | Estado pendiente hasta ensayo |
| D73 | Odoo DB sin filestore consistente | Diseñar punto de recuperación común | Verificar referencias y adjuntos |
| D74 | Deepquery índice sin ACL | Reconstruir usando documentos y metadatos autorizados | Negativo de tenant en staging |
| D75 | Firmatraza PDF sin evidencia | Reconciliar datos, hashes y eventos | No inferir validez legal del archivo |
| D76 | RPO insuficiente | Medir edad de punto recuperable | Modificar estrategia aprobada |
| D77 | RTO excesivo | Medir cada tramo de restauración | Optimizar con pruebas reales autorizadas |

## Gate

| ID | Síntoma | Diagnóstico | Criterio/decisión |
|---:|---|---|---|
| D78 | Todos los modelos pasan | Revisar 15 controles pendientes | No liberar como host endurecido |

Total: 78 recetas.
