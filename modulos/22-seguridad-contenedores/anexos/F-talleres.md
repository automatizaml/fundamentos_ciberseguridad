# Anexo F — Ocho talleres de diseño y análisis

Resolver con programas locales y plantillas; los pasos de staging son propuestas. No usar servicios o datos de clientes.

## 1. Imagen OCI de principio a fin

Ejecuta oci, capas, plataforma. Dibuja index→manifest→config/capa. Calcula digest SHA exacto de bytes originales; compara compressed descriptor y DiffID. Modifica un byte del blob propio (test_corrupt) y el tamaño del descriptor, no construir imagen ejecutable. Demuestra que el whiteout quita el nombre final pero el marcador público aún está en lower tar. Explica cómo cambia índice si se reemplaza AMD64 manteniendo ARM64. Entrega manifiesto, diffID, plataforma y evidencia negativa. El layout no posee ejecutable ni motor.

## 2. Contenedor mínimo y presupuesto

Ejecuta namespaces, runtime, uidmap, cgroup y sonda. Mapeo UID 10001 -> 110001 para rango 0:100000:65536. Calcula host 4096 MiB, reserva 1024, API 512, DB 1024, worker 1024: margen 512 MiB, antes de overhead y picos. CPU quota 150000 sobre período 100000 = 1,5 CPU. Distingue NNP, capability, seccomp, MAC y rootfs. Sigue guía referencia para preparar staging scratch sólo si VM aislada y motor instalado/autorizado; no ejecutar en VPS real. El ELF local probado carece de INTERP; Docker queda pendiente. Define oráculo de sonda y requisitos adicionales de E.

## 3. Red Compose para SaaS

Dibuja front, datos, jobs e indices; define origen/destino/protocolo/puerto/familia/rol. Ejecuta red, puertos y egreso. DB comparte datos con API, lo que no prueba ACL direccional; 5432 no publicado, proxy es único servicio con tráfico público en topología propuesta. Diferencia EXPOSE de publish y host_ip 127.0.0.1, 0.0.0.0 y ::. Planifica prueba de flujo legítimo y rechazo en lab, firewall proveedor/host y v4/v6. No tocar firewall ni escanear. Añade diez controles de autorización de aplicación y acceso administrativo.

## 4. Build y Compose reproducibles

Ejecuta contexto, dockerfile, cache, compose_modelo. Revisa orden, digest ficticio, USER, ENTRYPOINT exec y .dockerignore. Predice cambio de cache por padre/código/arch. Contrasta perfil con override read_only falso/privileged y clave duplicada, sólo parser. Diseña multistage de API ficticia con stage build y runtime, lock, base digest y toolchain identificados; sin secretos de build ni CACHE importado de PR. No ejecutar Dockerfile mutado. Entrega revisión estática, contexto allowlist, pruebas del perfil, criterios build/staging.

## 5. Supply chain y procedencia

Ejecuta sbom, vex, firma y procedencia. Crea grafo api->lib y parser; delta de versiones. Cada finding vinculado a digest/plataforma. Excepción que vence a hora 20 queda bloqueada justo en 20, y subject distinto no puede reutilizarse. Ed25519 válido no basta si identidad esperada no coincide. Dibuja pipeline de D, SBOM y provenance; explica diferencia entre firmar blob con key propia de aula y Sigstore keyless. Entrega política de admisión con cobertura/default-deny, no scanner real. No subir attestations reales ni llamar registry.

## 6. GitHub Actions y release atómico

Ejecuta git_aula, workflow y rollout. Repo temporal: padre correcto y dos commits; no push. PR sin credenciales, merge protegido, job build y release separados con mínimo permiso y runner efímero. Fija acciones a SHA completo revisado; los SHA ficticios no son acciones reales. Simula A rev0 a B rev1, si health=false vuelve A rev0, segunda promoción con rev0 se rechaza después de aceptar B. No es transacción sobre Docker; para migración de schema, plan compatibilidad y restore. Entrega matriz de autoridad por job, criterio canario y rollback.

## 7. Recuperación, telemetría y disponibilidad

Ejecuta health, telemetria, backup. Estados starting→healthy→unhealthy tras tres fallas consecutivas; distingue restart. API y worker registran release y estado; mensajes omitidos. Backup tar de dos archivos sintéticos no sobrescribe destino. Calcula RPO si copia a 02:00 y fallo 16:30: hasta 14h30; restore 60 GB / 40 MB/s = 25 min, RTO 60 deja 35 min. Define restore de DB y filestore/documentos/ACL, verifica hashes y permisos por actor, desactiva egreso externo en clon. Sin restore real no aceptar gate.

## 8. Arquitectura integrada de tus proyectos

Diseña una topología para Firmatraza, Deepquery y Odoo con roles de CPU/RAM, redes, volumen, secrets, logs, proxy, pipeline y backup; prioriza datos y límites de acceso. Usa plantillas. Identifica criterios de VM separada para parser no confiable, evita socket, separa runner. Calcula presupuesto de memoria con picos, no promedio exclusivo. Ejecuta gate: 28 condiciones locales, 23 no ejecutadas, PENDIENTE. Completa protocolo E como plan, no como resultado. Presenta decisión y riesgos remanentes para propietario; no afirmar auditoría de proyectos reales.
