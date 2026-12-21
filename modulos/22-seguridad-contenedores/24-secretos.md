# 24. Secretos de runtime, Compose, configuración y rotación

[Índice](README.md) · [Anterior](23-buildkit.md) · [Siguiente](25-compose.md)

**Objetivo observable:** explicar el mecanismo y sus límites; comprueba identidad y versión de referencia, no valor.

Distingue build secret, runtime secret, configuración y credencial de despliegue. Un token de DB usado por API no pertenece a imagen ni Git, ni a Dockerfile ARG/ENV. Variables de entorno pueden ser visibles en diversas vías de inspección/logs o procesos con autoridad suficiente; su uso exige análisis y minimizar exposición. Compose puede montar secretos como archivos en servicios explícitamente autorizados, con origen declarado; en Compose local el backend y semántica de permisos difieren de un secret store cifrado de orquestador. No confundir secrets de Compose con cifrado en reposo, KMS, o invisibilidad frente a host/daemon. Asegura el archivo de origen, entrega, duración, acceso y destrucción según contrato.

~~~text
secret store aprobado -> identidad de servicio -> referencia/version
                         API lee sólo lo necesario
                         worker recibe otra referencia
                         logs muestran ID, nunca valor
~~~

La política ficticia api recibe firma-db v2; worker recibe vector v3; la versión v1 debe dejar de autorizarse después del proceso de transición. Rotar requiere actualizar consumidores y proveedor coherentemente, ventana de dual credentials si soporta, test de nueva, revocación antigua y verificación de ausencia de uso no autorizado. Si detectas exposición como .env publicado, eliminar el archivo no basta: revoca/rota la credencial, revisa alcance, actividad y logs de evidencia acotada, no copies el valor en tickets. Revisa Git history, artefactos y cache únicamente dentro de alcance propio autorizado; no intentar recuperar secretos de terceros. No destruir evidencia indebidamente.

Para Firmatraza no mezcles clave de firma/evidencia, llave TLS, credencial DB, correo y token de despliegue. Para Deepquery acota claves LLM por proyecto y presupuesto, y no las entregues al indexador si no necesita invocar modelo. Usa IDs de versión y fecha de vencimiento para auditoría, no hash de contraseñas débiles. No se usan secretos reales en esta unidad.

## Consolidación práctica

Realiza el [laboratorio 18](laboratorios/18-secretos.md) con [código original](codigo/secretos.py). v1 revocada y actor worker no reciben firma-db; probar None/actor ausente. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R560, R562, R563, en [referencias](../../docs/referencias.md).
