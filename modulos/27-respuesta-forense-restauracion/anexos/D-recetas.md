# D. Recetas de diagnóstico por evidencia

Cada receta parte de observación sintética y demanda comprobación antes de conclusión. No es una secuencia operativa de contención real. En el laboratorio, reproducir mediante los códigos o negativas de A/B; si requiere fuente de plataforma, usar E como verificación pendiente.

| # | Síntoma | Evidencia a contrastar | Decisión y punto de detención |
|---:|---|---|---|
| 1 | Alerta sin fuente | binding.json y contrato de origen | Fuente no vinculada -> rechazar y solicitar owner; no buscar cuentas reales |
| 2 | Alerta de confianza baja | triage y criticidad | No descartar sólo por baja confianza; asignar revisión y ventana |
| 3 | Impacto desconocido | inventario, cobertura | Marcar unknown; pedir señal adicional, no declarar sin impacto |
| 4 | Ticket sin responsable | casos y expediente | Asignar propietario antes de avance de fase |
| 5 | Cambio de estado obsoleto | versión e historial | Releer estado, no sobreescribir por fuerza |
| 6 | Solicitud de autoaprobación | propuesta, roles | Separar aprobador y solicitante; no ejecutar |
| 7 | Aprobación vencida | timestamp y autorización | Volver a evaluar; no extender implícitamente |
| 8 | Recurso fuera de alcance | scope y binding | Detener y escalar; no probar activo real |
| 9 | Contención sin rollback | plan y dependencias | HOLD; tabletop y owner |
| 10 | Ciclo de dependencias | grafo y fases | Revisar la relación; no improvisar orden de arranque |
| 11 | Dependencia no inventariada | BIA/DFD | Actualizar inventario, no recuperar servicio parcial como completo |
| 12 | Fichero de origen no regular | lstat de temporal propio | Rechazar symlink, dispositivo o ruta distinta |
| 13 | Copia existe | nombre destino y exclusividad | Conservar copia anterior; nuevo expediente, no sobrescribir |
| 14 | Copia excede tamaño | límite de aula | Detener y justificar nuevo alcance |
| 15 | Hash distinto | manifest previo y copia | Aislar copia, investigar transferencia; no sustituir hash esperado |
| 16 | Hash igual sin procedencia | registro de custodia | No acreditar autenticidad; obtener anclaje/owner |
| 17 | Manifiesto tiene faltante | lista y digest | Retener expediente incompleto, no completar inventando bytes |
| 18 | Head de cadena cambia | copia de head previo | Registrar manipulación posible o defecto; preservar ambas versiones |
| 19 | Custodia sin rol | responsable y fechas | No afirmar custodia formal; solicitar validación |
| 20 | Imagen truncada | cabecera y offsets LAB27IMG | Rechazar formato; no intentar reparar evidencia original |
| 21 | Offset fuera de límites | tamaño esperado | Detener parser de aula; no montar disco real |
| 22 | ctime y mtime distintos | metadatos de archivo propio | Describir diferencia; no atribuir autor ni creación por ctime |
| 23 | Zona horaria ausente | timestamp original y configuración | Rechazar o marcar unknown; no asumir UTC |
| 24 | Eventos simultáneos | intervalos de incertidumbre | No afirmar precedencia si solapan |
| 25 | Reloj invertido | timestamp, recibido, desfase | Retener anomalía; no corregir original |
| 26 | ID repetido mismo payload | clave y hash | Contabilizar duplicado, mantener referencia de recepción |
| 27 | ID repetido payload distinto | clave y hash | Conservar conflicto, no elección silenciosa de último |
| 28 | Mismo ID otro tenant | binding y clave compuesta | Mantener registros separados |
| 29 | request_id faltante | evento normalizado | No correlacionar por coincidencia temporal sola |
| 30 | Asociación de distinto tenant | scope de ambos | Rechazar asociación aun con ventana correcta |
| 31 | Gap de ingesta | conteos y salud del colector | No inferir ausencia de ataque; ampliar incertidumbre |
| 32 | Log Linux no parsea | perfil de fixture y ref | Marcar rechazo; no aplicar a log real sin adaptación |
| 33 | XML DTD | parser cerrado y prueba | Rechazar documento; no expandir entidades |
| 34 | ID Windows desconocido | provider, channel y versión | Consultar documentación de evento; 90027 es inventado |
| 35 | Cloud sin ticket | auditoría y cambio aprobado | Revisión, no asumir malignidad |
| 36 | Cloud cuenta distinta | cuenta, región, tenant | Rechazar scope; no consultar credenciales |
| 37 | Dato personal fuera de proyección | allowlist, permisos | No divulgar, mantener bajo custodia autorizada |
| 38 | Hipótesis sin evidencia impacto | matriz support/unknown | Insufficient; pedir fuente complementaria |
| 39 | Hipótesis contradictoria | evidencias y ventana | Revisar en paralelo, no votar mayoría de alertas |
| 40 | Backup sin checksum previo | catálogo y fuente | No afirmar integridad; verificar según motor y restauración |
| 41 | Backup sólo en host afectado | inventario de objetos de aula | HOLD; fuente externa confiable y control de acceso |
| 42 | Target no cubierto | cadena de backup | No prometer PITR; determinar última posición válida |
| 43 | WAL/LSN con hueco | catálogo de segmentos | Escalar DBA; no regenerar segmentos faltantes |
| 44 | Restore sobre origen | identidad y paths | No ejecutar; crear destino nuevo |
| 45 | SQLite copia del archivo activo | modo WAL y API backup | Usar mecanismo nativo en temporal, no copiar archivos vivos |
| 46 | Backup SQLite con distinto conteo | expected y consulta | Revisar snapshot objetivo; no aprobar |
| 47 | Replay incompleto | checkpoints y transacción | Rollback y registrar posición; no saltar evento |
| 48 | Evento de tenant incorrecto | tenant en transacción | Abortar lote, no aplicar al vecino |
| 49 | TAR miembro no reconocido | allowlist y miembro | Rechazar, sin extraer archivos |
| 50 | TAR enlace simbólico | tipo de miembro | Rechazar, no seguir destino |
| 51 | Restauración PG objetos existentes | DB destino y owner | Detener; destino limpio, no --clean |
| 52 | PG permisos no recuperados | roles/grants/RLS | HOLD hasta negativos con dos identidades |
| 53 | SQL Server logical names distintos | FILELISTONLY | Revisar MOVE y nuevo destino; no REPLACE |
| 54 | CHECKDB con errores | salida acotada y DB | No reparar con pérdida ni autorizar; escalar |
| 55 | PDF ausente tras DB restore | IDs, versión, hash | No regenerar firma; reconciliar conjunto coherente |
| 56 | Índice RAG con ACL vieja | corpus, metadatos y versión | No usar índice como autoridad; reconstruir aislado |
| 57 | Filestore Odoo antiguo | referencias a adjuntos, versión | HOLD hasta consistencia de DB y filestore |
| 58 | Conteo igual, valor distinto | totales por tenant y filas | Comparar claves/contenidos exactos |
| 59 | Cliente cruzado en restore | pruebas negativas | HOLD, no publicar servicio |
| 60 | Login válido sin revocación | estado de identidad | Validar negativo y sesión; no confiar sólo en HTTP 200 |
| 61 | Notificación en staging | sink, egress y jobs | Detener antes de conectar app; no enviar OTP/email |
| 62 | Monitor sin señal | telemetría/health y ventana | HOLD hasta cobertura demostrada |
| 63 | RPO supera objetivo | último dato verificado | Documentar pérdida y negociación; no cambiar objetivo retrospectivo |
| 64 | RTO no incluye aceptación | inicio, fin y controles | Medir de interrupción a aceptación; marcar incompleto |
| 65 | Reporte sin evidencia | hechos y referencias | Reclasificar como hipótesis, enviar sólo borrador interno |
| 66 | Plazo normativo incierto | art.9, contexto y responsable | Escalar legal inmediatamente, no asumir exención ni plazo interno |
| 67 | Métrica con timestamps faltantes | denominador y unknown | Separar desconocidos; no convertir a cero |
| 68 | Acción correctiva sin retest | owner, fecha, evidencia | No cerrar; prueba eficaz con criterio |
| 69 | Restore técnico pasa, gate falla | controles de seguridad y owner | HOLD; no conectar DNS ni abrir servicio |
