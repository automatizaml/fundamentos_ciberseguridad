# 37. Git, tags, commits, ramas protegidas y revisiones

[Índice](README.md) · [Anterior](36-slsa.md) · [Siguiente](38-github-actions.md)

**Objetivo observable:** explicar el mecanismo y sus límites; repo temporal aislado, identidad fija, HEAD, parent y status.

Git identifica objetos de contenido y commits que apuntan a árbol y padres, además de metadatos. Modificar archivo cambia blob/tree y normalmente commit; el mismo árbol puede pertenecer a commits con padres/autor/fecha diferentes. SHA-1 de commit Git no es digest OCI SHA-256; no intercambiar. En el laboratorio se crea repo privado temporal, dos commits con datos sintéticos, fechas e identidades ficticias y hooks desactivados, configuración independiente y sin remotos. Comprueba 40 caracteres, cambio, padre y working tree limpio; no firma commits ni publica nada. Registrar "HEAD" sin resolver commit permite que referencia se mueva; release debe fijar identificador exacto.

Una rama protegida o ruleset puede exigir reviews, checks, restricción de push y otras reglas según plataforma/edición. No basta crear workflow si atacante puede cambiar el workflow y regla en mismo PR con privilegios excesivos. Protege cambios a Dockerfile, lock, Actions, infraestructura, políticas de release y configuración de secrets por revisión apropiada. Evita autorizar al runtime a escribir repo. Un tag semántico puede moverse; una firma de tag/commit ayuda a autenticar identidad cuando validación de confianza es correcta, no garantiza calidad de código.

Manual de CI: desde PR revisado, tests y análisis sin secrets; merge solo con controles; release desde commit protegido; build reproducible y manifest; ingresar al registry con permisos limitados; promoción con autorización aparte y retest. Documenta rollback por digest; no "rebuild del commit viejo" sin fijar materiales, porque puede generar D distinto. Si se requiere revertir fuente, un commit revert mantiene historia; recuperación de datos requiere plan adicional. El programa git_aula no toca este repositorio de curso, sólo fixture.

## Consolidación práctica

Realiza el [laboratorio 27](laboratorios/27-git_aula.md) con [código original](codigo/git_aula.py). Dos commits de contenido distinto producen SHA distintos; no prueba revisión ni firma. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R587, R588, R589, en [referencias](../../docs/referencias.md).
