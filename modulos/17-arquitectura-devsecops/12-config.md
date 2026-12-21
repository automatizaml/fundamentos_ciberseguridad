# 17.12 — Configuración como código y baseline de contenedores

[Índice](README.md) · [Laboratorio L](laboratorios/L-config.md)

**Objetivo:** reconocer configuración de alto impacto en contenedores y especificar un baseline comprobable.

El código de aplicación no es toda la superficie. La identidad del proceso, sus permisos, montajes y red definen el impacto de un fallo. Una estrategia de configuración como código expresa decisiones de seguridad en un artefacto revisable y compara la realidad con la expectativa. Revisar archivo no garantiza que el runtime lo aplica. Un entorno puede incorporar overrides, perfiles, imágenes reconstruidas, variables y privilegios de ejecución.

config.py valida un objeto JSON-like de aula con nueve campos y valores esperados. La imagen usa una referencia lab-app@sha256: seguida de un digest ficticio de 64 hex; validar sintaxis no demuestra que exista esa imagen. El UID debe ser entero positivo, el filesystem raíz de solo lectura, sin modo privilegiado, capabilities drop ALL, sin publicaciones de puerto, red app, lista de referencias a secretos DB_REF_LAB y healthcheck habilitado. El perfil aplica a un servicio interno hipotético; el gateway puede requerir otra política. La referencia de secreto es un nombre ficticio, no su contenido. El programa jamás instala Docker, carga imágenes ni toca configuración.

| Política | Justificación | Qué falta probar |
|---|---|---|
| imagen fijada por digest | identidad del artefacto | obtención/política de procedencia |
| usuario no root | mínimo privilegio | UID efectivo y permisos reales |
| rootfs lectura | limitar escrituras | directorios temporales autorizados y mounts |
| no privilegiado/capabilities | acotar funciones de kernel | restricciones efectivas y contexto |
| sin publicaciones | limitar exposición | bind/red/firewall efectivo |
| referencias de secretos | separar configuración y valores | proveedor, permisos y rotación |
| healthcheck | detectar degradación | que la prueba representa salud del servicio |

El UID no root en contenedor no equivale a rootless de Docker o un aislamiento completo. Una raíz de lectura puede coexistir con montajes escribibles; revisar cada punto. Un healthcheck no acredita seguridad. La construcción de imágenes en varias etapas puede reducir contenido runtime; revisar base, dependencias, contexto de build, artefactos y permisos, no asumir que la reducción de tamaño garantiza menor riesgo. No pasar credenciales como datos de build que quedarían en capas o historial; los mecanismos de secretos deben revisarse según plataforma (R284, R286).

**Actividad:** cambia varios campos simbólicos (UID 0 y publicación 8080) y predice los fallos. Explica qué prueba adicional exigirías si el archivo fuera Compose real. El módulo 22 tratará configuración real autorizada de contenedores. Referencias R284, R286, R255.
