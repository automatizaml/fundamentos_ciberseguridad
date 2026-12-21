# 23. BuildKit, DAG, caché, build args y secretos de construcción

[Índice](README.md) · [Anterior](22-multistage.md) · [Siguiente](24-secretos.md)

**Objetivo observable:** explicar el mecanismo y sus límites; la clave depende de padre, instrucción, inputs y plataforma.

BuildKit representa build como dependencias y puede calcular/reutilizar caché; cambios de un input, instrucción, plataforma o stage padre alteran reutilización según reglas concretas. El modelo de clave incluye parent, identificador de instrucción, inputs y plataforma con serialización fijada. Cambiar src=a a src=b altera SHA-256; reordenar claves del mapa semántico no lo hace en nuestra serialización. BuildKit no usa exactamente esta función y sus claves incluyen detalles dependientes del frontend y operación.

Caché acelera builds, no garantiza parche reciente. --no-cache puede recalcular pasos, pero no equivale a --pull ni garantiza versiones fijas; un tag mutable puede resolver distinto. Si un RUN instala paquetes sin lock, repositorio cambia entre builds, y un caché antiguo puede conservar resultado mientras input de repo no se refleja del modo que imaginabas. Define política de refresh/rebuild y fija bases/locks con renovación controlada. Caches exportadas o importadas son recursos de confianza: separa PR no confiable de release, scopes por proyecto/versiones y verifica artefactos. No expongas caché con material sensible.

ARG/ENV no deben transportar credenciales. BuildKit secret mounts permiten exposición temporal al paso autorizado, pero código ejecutado en ese paso puede leerlo y escribir/loguear/copiar si no se controla. SSH mounts implican confianza en uso de agente; no se necesitan para sonda. No imprimir secretos ni pasarlos por argumentos. Cambiar el valor del secret no garantiza invalidar caché; consulta reglas y usa inputs no sensibles para política de refresco cuando proceda. La práctica cache.py sólo usa textos ficticios; ningún builder, cache remoto o secret real.

## Consolidación práctica

Realiza el [laboratorio 17](laboratorios/17-cache.md) con [código original](codigo/cache.py). Cambiar plataforma/código/padre altera digest, reordenar claves conserva serialización; no BuildKit real. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R553, R559, R560, R561, en [referencias](../../docs/referencias.md).
