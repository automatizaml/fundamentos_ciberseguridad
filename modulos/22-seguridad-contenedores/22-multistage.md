# 22. Multistage, toolchain, imágenes mínimas y cadena de dependencias

[Índice](README.md) · [Anterior](21-dockerfile.md) · [Siguiente](23-buildkit.md)

**Objetivo observable:** explicar el mecanismo y sus límites; identifica las cinco líneas del perfil, digest ficticio y usuario.

En un Dockerfile multistage existen varios FROM que representan stages. Un stage build puede contener compilador y fuentes, y runtime recibe artefactos seleccionados con COPY --from. Separar reduce superficie de imagen final, bytes y paquetes del toolchain, pero no elimina su influencia en binarios resultantes. Un compilador alterado o dependencia del build compromete runtime aunque no esté presente en sus capas. Registra bases de todos los stages y lockfiles en procedencia.

~~~text
stage build: fuente + toolchain fijado + deps -> artefacto
stage runtime: base mantenida + artefacto + runtime deps -> imagen
~~~

Ejemplo Next.js: build produce salida de aplicación y dependencias runtime requeridas por el modo de empaquetado; no copies todo node_modules de dev si no es necesario, pero verifica ejecución, archivos estáticos, caché/escritura y compatibilidad de libc/arquitectura. Python: construir wheel en stage compatible y usar artefacto/hash en runtime puede evitar compilador, no dependencias dinámicas necesarias. Odoo custom addons: fija revisión de upstream y addons propios; el runtime debe incluir dependencias requeridas y un proceso reproducible de migraciones; no descargar addons durante startup sin revisión.

Distroless/minimal reduce herramientas interactivas, pero puede complicar diagnóstico; establece mecanismos de telemetría y pruebas externas de staging. Alpine musl puede necesitar ruedas distintos a glibc. No elijas imagen sólo por tamaño: evalúa soporte, parches, compatibilidad, licencias y necesidad operacional. La sonda estática tiene un único stage para evitar red y enseñar base scratch, no pretende copiar el build multistage real. En producción la promoción es por digest exacto y lleva el SBOM runtime y evidencia de los materiales de build. Es mejor reconstruir imagen parcheada y probar que instalar paquetes a mano dentro de un contenedor mutable y perder trazabilidad.

## Consolidación práctica

Realiza el [laboratorio 16](laboratorios/16-dockerfile.md) con [código original](codigo/dockerfile.py). Cambio a tag o root, omitir COPY o añadir línea fuera del conjunto deben marcarse. No construir mutación. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R554, R558, R559, en [referencias](../../docs/referencias.md).
