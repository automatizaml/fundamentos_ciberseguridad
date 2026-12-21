# Anexo E — Protocolo de validación Docker/Compose y supply chain

**PENDIENTE/NO EJECUTADO:** todos los criterios siguientes. Sólo en VM propia desechable, con consola/snapshot/restore probado, entorno nominal sin red de producción, proyecto único, datos y actores sintéticos, herramientas y versiones autorizadas. No explorar otros contenedores, no probar escapes, no elevar privilegios ni debilitar perfiles para "ver qué pasa". No arrancar imágenes desconocidas. Excepciones requieren owner y retest. No aplicar a Firmatraza, Deepquery u Odoo reales. La sonda sin red acota un taller; otras comprobaciones se diseñan con fixtures inocuos y no se automatizan aquí.

| ID | Control | Positivo | Negativo / criterio de fallo |
|---|---|---|---|
| E01 | Inventario | Engine, Compose, arch, OS, driver | Desconocido: bloquear |
| E02 | Contexto | Daemon corresponde a VM esperada | Contexto ambiguo: detener |
| E03 | Consola/restore | Reversión VM ensayada | Sin recuperación: bloquear |
| E04 | Daemon IAM | Administrador autorizado nominal | Actor fixture fuera de rol no tiene acceso |
| E05 | Socket | App opera sin socket | No monta socket ni comparte autoridad |
| E06 | User | UID/GID esperado efectivo | UID root no previsto |
| E07 | Userns/rootless | Mapeos y modo según diseño | No atribuir alcance si ausente |
| E08 | Mount namespace | Vista prevista con fixtures | Ruta no autorizada no accesible |
| E09 | PID namespace | Árbol propio previsto | No compartir PID host sin excepción |
| E10 | Network namespace | Interfaz y ruta esperadas | No host mode sin necesidad |
| E11 | NNP | Marca efectiva en sonda | Ausencia bloquea perfil |
| E12 | Caps | Conjunto requerido mínimo | Capacidad adicional inesperada |
| E13 | Seccomp | Operación legítima inocua | Operación de fixture no prevista rechazada |
| E14 | MAC | Perfil efectivo soportado | Acceso a objeto de fixture no permitido denegado |
| E15 | Rootfs | Lectura de app y flag ro | Escritura de fixture no prevista rechazada |
| E16 | Volumen | Estado propio persistente | Escritura a recurso ajeno rechazada |
| E17 | Tmpfs | Temporales propios acotados | No estado durable en tmpfs |
| E18 | UID de volume | Permiso previsto y propiedad correcta | Rechazo de actor ajeno |
| E19 | CPU | Presupuesto efectivo y carga inocua | Throttling/picos medidos, no degradación inaceptable |
| E20 | Memoria | Presupuesto y workload previstos | Presión medida sin afectar host; plan de aborto |
| E21 | Tasks | Límite efectivo | Concurrencia no desborda; sin fork bomb |
| E22 | Señales | Cierre ordenado de fixture | No pérdida de transacción prevista |
| E23 | Health | Servicio listo y transacción de prueba | Estado unhealthy distinguido de restart |
| E24 | Dependencias | Reconexión tras recuperación de fixture | No falso éxito durante indisponibilidad |
| E25 | Redes | Matriz de flujos requeridos | Red compartida no implica autorizar todo |
| E26 | Puertos | Sólo publicación necesaria | DB no publicada; probar origen staging autorizado |
| E27 | IPv6 | Política efectiva v6 y v4 | No exposición no prevista |
| E28 | Firewall | Capas y backend confirmados | No falsa protección del INPUT |
| E29 | Egress | Destino propio simulado requerido | Salida no necesaria denegada sin contactar externo |
| E30 | Secret runtime | Referencia efímera prevista | Otro actor no recibe la referencia; no mostrar valor |
| E31 | Compose | Validación y config efectiva de fixture | Override inseguro detectado antes de ejecución |
| E32 | Contexto build | Sólo archivos necesarios | Marcador público excluido; no secretos reales |
| E33 | BuildKit | Build de artefacto propio | Sin downloads no autorizados |
| E34 | OCI | Digest/size/diffIDs exactos | Corrupción o metadata divergente rechazada |
| E35 | Multiarch | Manifest/plataforma esperados | Arquitectura distinta rechazada |
| E36 | Registry | Repositorio autorizado y digest | Tag distinto no cambia selección |
| E37 | Registry IAM | Push/pull por roles | Actor fixture sin push no puede publicar |
| E38 | SBOM | Inventario sujeto a digest/plataforma | Cobertura ausente bloquea |
| E39 | Scanner | DB vigente y versión | Falla/DB ausente no significa 0 hallazgos |
| E40 | VEX | Evidencia y excepción vigente | Expirada/digest diferente bloqueados |
| E41 | Firma | Identidad/claves/issuer esperados | Otro firmante o digest rechazado |
| E42 | Procedencia | Commit/material/builder aprobado | Subject distinto bloquea |
| E43 | CI | Runner aislado, job mínimo | PR no confiable no obtiene secrets |
| E44 | Release | Promueve mismo digest con aprobación | Rebuild/estado obsoleto bloqueado |
| E45 | Logs | Eventos sintéticos mínimos y retención | No imprimir tokens; pérdida señalizada |
| E46 | Restore | DB/docs sintéticos consistentes | Sin retest/ACL/hash no aprobar |
| E47 | Canary | Salud, latencia y negativos cumplen | Fallo activa aborto/revisión |
| E48 | Cierre | Estado y evidencia por control | Cualquier control crítico faltante: PENDIENTE |

48 verificaciones propuestas, no equivalen a 48 tests ejecutados. El integrador agrupa ausencias en 23 condiciones. Registra oráculo, alcance, versiones, fecha, responsable, decisión, excepción/vencimiento y siguiente paso. 
