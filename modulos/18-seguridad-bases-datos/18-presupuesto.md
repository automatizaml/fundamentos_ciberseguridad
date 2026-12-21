# 18.18 — Disponibilidad, planes, cuotas, índices y límites de recursos

[Índice](README.md) · [Laboratorio R](laboratorios/R-presupuesto.md) · [Código](codigo/presupuesto.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio R.

Un usuario autenticado y autorizado todavía puede generar trabajo excesivo: consultas sobre períodos muy largos, joins de alta cardinalidad, reportes masivos, N+1 de ORM, búsquedas de texto costosas y repetición concurrente. La seguridad de disponibilidad exige presupuestos por servicio y tenant, y también límites globales para que un cliente no degrade a todos. Proteger el pool de saturación, limitar espera en cola y aplicar backpressure. Un LIMIT limita las filas devueltas, no necesariamente el trabajo ejecutado: el plan puede escanear, ordenar o agregar gran cantidad antes de producir N filas.

Índices: una PK compuesta (tenant,id) soporta punto de acceso por par. Filtros por tenant, estado y fecha pueden beneficiarse de un índice acorde al orden de columnas y patrón de consulta; evaluar selectividad y orden de paginación. Un índice también tiene costo de almacenamiento, escritura y mantenimiento. Las estimaciones dependen de estadísticas y distribución, no todos los índices se usan. En RLS, predicados aplicados por política forman parte de la consulta y pueden afectar planes. No retirar RLS para mejorar rendimiento; revisar predicados, índices, cardinalidad y consulta bajo rol real. Analizar planes en copia aislada con volumen sintético representativo y diferenciar tiempo de ejecución, tiempo de espera y transferencia de resultados.

work_mem puede aplicarse por operación de sort/hash, por worker y por conexión, no es una cuota global. Multiplicar por concurrencia y número de operaciones para no sobredimensionar memoria. temp_file_limit, statement_timeout, lock_timeout, conexión y cuota de aplicación se complementan; no garantizan por sí solos que un host no se sature. Limitar exportaciones, tamaños de lote, página y longitud de patrón. En escrituras, acotar transacciones largas para evitar locks y retardos de mantenimiento. En cargas masivas, usar jobs con presupuesto, estado, idempotencia y aislamiento, no una solicitud web que queda abierta.

Un ejemplo de presupuesto didáctico admite límite <=100, hasta 50 ids, ventana <=31 días, máximo 5 concurrentes; no son parámetros recomendados universalmente. Ajustar con métricas, capacidad, SLA y prioridad del negocio. El laboratorio sólo valida los números y límites, no ejecuta consultas de estrés. Probar valores en el límite, fuera de rango y tipos ambiguos. La aplicación debe rechazar antes de adquirir conexión si la solicitud no es admisible y registrar categoría sin información sensible.

Para un SaaS de reportes, manejar diferentes colas/prioridades para consultas interactivas y cargas de BI. Calcular capacidad total del pool por proceso y cuenta. Verificar latencias con tráfico propio en staging autorizado, no usar clientes reales para pruebas de saturación.

## Referencias

R295, R309, R317, R320; consultar [fuentes primarias y versiones](../../docs/referencias.md).
