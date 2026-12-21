# 20.20 — Refresh tokens, familias, rotación y detección de reuso

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L19-refresh.md) · [Código](codigo/refresh.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Por qué no extender indefinidamente el access token

Access token corto reduce ventana de autoridad, refresh permite renovar bajo concesión, vínculo cliente y política. Refresh es generalmente más sensible porque puede producir nuevas credenciales. Guardar en backend seguro según patrón, nunca en logs ni URL; cliente público requiere mecanismos de protección exigidos en BCP (rotación o sender-constraining según escenario). No se presenta al resource server como bearer de documento. No aumenta scopes ni audiencia por solicitud unilateral. Tiempo absoluto, inactividad, revocación de sesión y baja del sujeto condicionan renovación; auth_time no se reinicia por refresh.

### Familia y transición

Cada refresh raw aleatorio tiene digest almacenado, familia, cliente, estado de consumo y expiración. Rotar consume anterior y crea sucesor con la misma familia, sin ampliar exp absoluta. Si raw consumido reaparece, detecta señal de reuso y revoca familia según política; podría deberse a carrera legítima, por eso cliente coordina single flight y el diseño define respuesta. No almacenar raws en DB si el verificador puede operar por digest de alta entropía. La revocación debe propagarse a tokens posteriores y access tokens por mecanismo del despliegue; este fixture no emite access tokens de refresh.

```mermaid
flowchart LR
 A[Activo token 1] -->|Canje| B[Usado token 1]
 B --> C[Activo token 2]
 B -->|Reutilización observada| D[Familia revocada]
 C -->|Consulta familia| D
```

SQLite real: BEGIN IMMEDIATE adquiere lock de escritura; se lee estado bajo transacción, actualiza usado e inserta sucesor. Si falla inserción, rollback debe restaurar usado=0. El test crea trigger de aula que aborta inserción y comprueba estado anterior; no hay impacto fuera de :memory:. Reuso actualiza familia revocada, el siguiente token ya no autoriza. El cliente incorrecto no consume ni revoca familia. Expira en instante 300 del reloj lógico. Producción con PostgreSQL/Redis exige transacción/lock/CAS y unique constraints, pruebas de dos conexiones y pérdida de respuesta. No extrapolar BEGIN IMMEDIATE como mecanismo PostgreSQL; consultar módulo 18 y semántica de cada motor.

### Diseño de concurrencia y recuperación

Si el servidor rota pero respuesta se pierde, cliente podría reintentar anterior; política estricta detecta reuso y fuerza reauth. Alternativas de gracia/reintento seguro requieren diseño y análisis de replay, no aceptar anterior indefinidamente. Usa idempotencia de protocolo si soportada y coordinación de pestañas/backend. Logs registran familia pseudónima, resultado ROTADO/REUSO/INVALIDO sin raw/digest ni IP innecesaria. Alerta reuso, revocar, evaluar sesiones vigentes y notificar con procedimiento de incidente.

**Pregunta:** la misma familia comparte plazo absoluto. Si el sucesor recibe exp nueva sin límite, refresh podría persistir indefinidamente incluso sin nueva autenticación.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L19-refresh.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R399, R401, R412 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
