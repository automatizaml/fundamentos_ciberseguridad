# 21. Dockerfile: FROM, RUN, COPY, USER, ENTRYPOINT y CMD

[Índice](README.md) · [Anterior](20-contexto.md) · [Siguiente](22-multistage.md)

**Objetivo observable:** explicar el mecanismo y sus límites; identifica las cinco líneas del perfil, digest ficticio y usuario.

Dockerfile describe construcción y defaults de ejecución. FROM selecciona base/stage; RUN ejecuta construcción; COPY incorpora contenido; WORKDIR cambia directorio para instrucciones posteriores; USER establece identidad por defecto para determinadas instrucciones y runtime; ENTRYPOINT y CMD determinan comando/defaults según combinación y forma; EXPOSE informa puerto, HEALTHCHECK define prueba de salud y VOLUME tiene semántica según motor. La configuración de runtime puede override de defaults: USER no-root en imagen no basta si el despliegue la redefine. El Dockerfile es código que se ejecuta en fase build.

El código examina un perfil estricto de cinco líneas donde FROM apunta a digest ficticio, copia un app.py fixture, usa 10001 y ENTRYPOINT exec. No es parser general; rechaza cosas válidas fuera del perfil, incluidos stages, continuaciones, flags no previstos o base distinta. Es ejemplo de contrato positivo, no linter universal. La base ficticia .invalid nunca se intenta resolver.

Recomendaciones técnicas: elegir base mantenida y de procedencia conocida; pin por digest más política de actualización, no latest; usar directorio/contexto mínimo; separar dependencias de build y runtime; no introducir secretos en ARG/ENV; controlar usuario y permisos de los archivos copiados; no usar comandos que dependen de estado no fijado sin justificación; inspeccionar metadatos y SBOM resultante. Para sonda sin dependencias externas, FROM scratch es especial: no hay rootfs convencional, shell, CA ni gestor paquetes. Copiar binario dinámico sin su intérprete y librerías fallará. Compila estático propio y verifica ELF. Para FastAPI/Next.js u Odoo, scratch no es sustituto simple de runtime completo; las bases mínimas requieren librerías, CA, zona horaria si aplica y manejo de señales. Reducir superficie no significa sacrificar parches ni telemetría.

## Consolidación práctica

Realiza el [laboratorio 16](laboratorios/16-dockerfile.md) con [código original](codigo/dockerfile.py). Cambio a tag o root, omitir COPY o añadir línea fuera del conjunto deben marcarse. No construir mutación. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R554, R556, R557, en [referencias](../../docs/referencias.md).
