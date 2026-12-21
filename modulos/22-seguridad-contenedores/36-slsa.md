# 36. Procedencia, in-toto, SLSA y material de build

[Índice](README.md) · [Anterior](35-firmas.md) · [Siguiente](37-git.md)

**Objetivo observable:** explicar el mecanismo y sus límites; compara digest, source commit, builder, buildType y materiales.

Procedencia registra relación declarada entre artefacto y proceso de construcción, fuente, builder, parámetros y materiales. Un SBOM responde principalmente "qué contiene"; una procedencia responde "cómo y de qué se obtuvo"; firma responde "quién o qué clave avaló estos bytes". Son complementarias. Una attestación in-toto suele tener subject, predicateType y predicate conforme al esquema, y un envelope firmado como DSSE en ciertos ecosistemas. SLSA especifica tracks/levels y requisitos de procedencia/plataforma; usar un JSON similar no concede nivel SLSA. En SLSA Build, niveles mayores requieren garantías progresivas como autenticidad y fortalecimiento/aislamiento de build; consulta edición fijada (v1.1 como referencia del curso, no afirmar última).

Modelo procedencia.py usa subject digest exacto, source commit, builder aprobado, build_type y materials fijos de fixture. Check rechaza commit distinto o builder alterno. No firma por sí mismo; combina con firma de aula para ver que la validez criptográfica y contenido autorizado son dos comprobaciones distintas. Una firma sobre una procedencia cuyo subject apunta a otro digest no avala release solicitado; una procedencia sin firma verificable puede falsificarse. Un build con CI que acepta PR no confiable y credenciales privilegiadas puede generar artefacto inesperado que la plataforma legítimamente firma si falta política de origen. Verifica fuente/ref, workflow/buildType, parámetros, memoria de cambios y control de plataforma.

Ejemplo de gate: commit C revisado, lock L, base manifest B, plataforma amd64, builder I. Output manifest D. Attestation P subject D y materiales C/L/B. SBOM S subject D. Release exige D, I, C autorizados, firma confiable, S asociado, estado de vulnerabilidades vigentes y prueba staging. Si cambia base B, se construye D2 y se repite revisión. No promover sólo porque nombre de imagen o versión semántica coinciden.

## Consolidación práctica

Realiza el [laboratorio 23](laboratorios/23-procedencia.md) con [código original](codigo/procedencia.py). Cambiar source o builder falla aunque otros campos válidos; no firma por sí misma. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R584, R585, R586, en [referencias](../../docs/referencias.md).
