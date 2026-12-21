# Anexo D — Diagnóstico por síntomas

Recetas de decisión de referencia, no ejecutadas contra un motor. VM propia con alcance explícito y datos sintéticos. Consultas acotadas del [anexo C](C-consultas.md); ninguna receta autoriza cambios.

## Motor

| ID | Síntoma | Comprobar | Decisión |
|---:|---|---|---|
| D01 | CLI muestra otra versión | Confirmar daemon y API en contexto autorizado | No confundir Docker Desktop/Engine Ubuntu |
| D02 | Contexto inesperado | Revisar DOCKER_CONTEXT/DOCKER_HOST localmente con owner | Cancelar, no actuar sobre endpoint no identificado |
| D03 | Permiso al socket | Revisar identidad y control administrativo | No hacer socket world-writable |
| D04 | App necesita operar contenedores | Separar actor deploy de app | No montar Docker socket a backend |
| D05 | Rootless no aplica límites | Comprobar cgroup v2/delegación y versión | No afirmar enforcement si no existe |
| D06 | Imagen id != repo digest | Separar config ID, manifest e índice | Comparar identidad de release correcta |

## OCI

| ID | Síntoma | Comprobar | Decisión |
|---:|---|---|---|
| D07 | Digest distinto tras recomprimir | Comparar SHA comprimido y diff_id | No tratar como misma distribución sin verificación |
| D08 | JSON reordenado | Hashear bytes exactos del manifest original | No reserializar para validar |
| D09 | Whiteout oculta archivo | Revisar capas anteriores de fixture | Nunca incluir secreto en capas |
| D10 | Exec format error | Comparar manifest, plataforma y ELF | Rebuild para arquitectura autorizada |
| D11 | Imagen scratch falla al arrancar | Verificar ELF estático y entrypoint | No introducir shell privilegiado |
| D12 | SBOM vacío en scratch | Componentes estáticos/toolchain | No declarar sin dependencias |

## Identidad

| ID | Síntoma | Comprobar | Decisión |
|---:|---|---|---|
| D13 | UID root dentro | Comprobar USER/config runtime y mapeo | No equiparar root interior a host sin contexto |
| D14 | Volumen inaccesible tras userns | Mapeos, owner y migración | No chmod 777 recursivo |
| D15 | Permiso denegado | DAC, MAC, mount, caps, syscall | Identificar capa antes de cambiar |
| D16 | Seccomp bloquea función | Confirmar perfil y operación legítima | No usar unconfined/privileged de forma genérica |
| D17 | NNP pero caps presentes | Inspeccionar conjunto efectivo | NNP no elimina existentes |
| D18 | Read-only y backend falla | Ruta de estado, cache, tmpfs y permisos | Excepción mínima, no todo rootfs |

## Red

| ID | Síntoma | Comprobar | Decisión |
|---:|---|---|---|
| D19 | API y DB misma bridge | Matriz de flujos y pertenencias | No inferir autorización por reachability |
| D20 | Proxy ve DB | Examinar redes, flujos y roles | Eliminar dependencia innecesaria previa prueba |
| D21 | DB tiene published port | Comparar YAML compuesto y binding efectivo | Bloquear release si no previsto |
| D22 | UFW niega pero Docker publica | Trayecto DNAT/forwarding y backend | Revisar ambos planos y v6 |
| D23 | Bind loopback | Versión y gateway mode, capa host | Prueba negativa propia antes de declarar |
| D24 | IPv6 inesperado | EnableIPv6, publish y proveedor | Control equivalente o no aplicable justificado |
| D25 | Egress API no funciona | DNS, proxy, ruta, auth y destino | No abrir salida universal |
| D26 | Contenedor cambia IP | DNS de servicio y reconexión | No IP hardcoded |

## Volumen

| ID | Síntoma | Comprobar | Decisión |
|---:|---|---|---|
| D27 | Mount oculta configuración | Revisar destino y tipo mount | No modificar imagen a ciegas |
| D28 | Capa escribe sin volumen | Diagnóstico diff de fixture y paths estado | Persistir sólo datos necesarios |
| D29 | Eliminación no recupera espacio | Refs y volumen/caché, df/inodos | No prune/borra data-root |
| D30 | tmpfs sin límite | Dimensionar pérdida y memoria | No poner DB allí |
| D31 | Filestore y DB inconsistente | RPO común y verificación de adjuntos | Restore de ambas fuentes |

## Build

| ID | Síntoma | Comprobar | Decisión |
|---:|---|---|---|
| D32 | Dockerignore mal definido | Lista allow y hashes de contexto | No enviar home/env |
| D33 | Build local distinto CI | Commit, toolchain, lock, arch, args | Reproducibilidad requiere materiales |
| D34 | Tag base cambia | Comparar manifest digests | Pin y actualización aprobada |
| D35 | Cache vieja | Padre, instrucciones, lock y política refresh | No-cache no garantiza latest ni fix |
| D36 | Stage build tiene dependencias no runtime | Inventario build y runtime | No excluir influencia del toolchain |
| D37 | Credencial en ARG/ENV | Evitar build secret persistido, rotar si expuesta | No borrar sólo en capa posterior |
| D38 | Artifact dinámico en scratch | readelf -l de fixture | Elegir runtime compatible |

## Compose

| ID | Síntoma | Comprobar | Decisión |
|---:|---|---|---|
| D39 | Override quita read_only | Comprobar config compuesta | Bloquear política, no leer solo base |
| D40 | Variable ausente | Validación de fuentes/interpolación sin secrets | Resolver en staging autorizado |
| D41 | Clave YAML duplicada | Parser estricto y CLI donde aplique | No confiar en interpretación visual |
| D42 | Proyecto incorrecto | Nombre/control/labels y VM | No detener proyecto ajeno |
| D43 | Service healthy pero API falla | Readiness, dependency, proxy | Prueba de negocio sintética |
| D44 | Unhealthy no reinicia | Separar health y restart policy | Diseñar control explícito |
| D45 | Salida SIGTERM pierde job | Gracia, drenaje, idempotencia | Retest de cierre consistente |

## Recursos

| ID | Síntoma | Comprobar | Decisión |
|---:|---|---|---|
| D46 | OOMKilled | Cuota, eventos cgroup y pico | Ajustar con workload medido |
| D47 | CPU quota baja | Throttling, tiempo y cola | No confundir porcentaje de CPU |
| D48 | PidsLimit | Workers/hilos y recuento | No desactivar sin presupuesto |
| D49 | Logs llenan disco | Driver/rotación/tasa/inodos | No eliminar evidencia indiscriminada |
| D50 | DB sin conexiones | Pool por worker y max DB | Retest y límites, no subir indiscriminado |

## Supply chain

| ID | Síntoma | Comprobar | Decisión |
|---:|---|---|---|
| D51 | Etiqueta mutada tras build | Comparar digest esperado | Promover D, no resolver tag |
| D52 | SBOM es de otra arquitectura | Subject y plataforma | Obtener evidencia para hijo efectivo |
| D53 | Scanner no detecta paquetes | Cobertura, DB y ecosistemas | No PASS si ausencia de evidencia |
| D54 | Backport distro | Advisory y versión distro | No deducir por número upstream |
| D55 | Excepción vencida | Fecha, digest, aprobación | Bloquear y re-evaluar |
| D56 | Firma válida de identidad distinta | Trust root, issuer/identity y policy | Rechazar aunque firma criptográfica OK |
| D57 | Provenance subject otro | Vincular digest y fuentes | No promover |

## CI

| ID | Síntoma | Comprobar | Decisión |
|---:|---|---|---|
| D58 | PR ejecuta workflow privilegiado | Revisar trigger, checkout, runners y token | Separar confianza/autoridad |
| D59 | Action usa tag mutable | Pin SHA completo revisado | No asumir pin=confiable |
| D60 | Runner persistente compartido | Aislamiento, credenciales y recursos previos | Runner por confianza/efímero |
| D61 | OIDC policy amplia | Issuer/audience/ref/subject | Restringir claims soportados |
| D62 | Job skipped | Gate distingue ausencia/retcode | No marcar PASS |
| D63 | Rebuild luego de verify | Comparar digest resultante | Promover mismo artefacto |

## Release

| ID | Síntoma | Comprobar | Decisión |
|---:|---|---|---|
| D64 | Dos promociones concurrentes | Revision/digest CAS y reconciliación | Rechazar stale |
| D65 | Migración schema irreversible | Compatibilidad y restore de datos | Rollback imagen solo no basta |
| D66 | Canario degrada latencia | Criterio de aborto y salud | Detener promoción |
| D67 | Restore falla | Verificar bytes, DB y negocio | Gate pendiente |
| D68 | Modelos pasan, Docker no probado | Revisar 23 pendientes | No certificar infraestructura |

Total: 68 recetas.
