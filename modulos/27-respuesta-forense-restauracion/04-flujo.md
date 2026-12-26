# 04. Expediente, estados y controles de transición

[Índice](README.md) · [Código relacionado](codigo/casos.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Un incidente necesita un identificador único, tiempo de apertura, alcance, dueño, estado, prioridad, evidencia vinculada y siguientes acciones. El expediente no es hilo informal de chat. La plataforma SOC puede agrupar alertas, pero debe mantener registros originales y un registro de decisión. Un caso no se cierra porque dejó de haber alertas; cierre exige control validado, monitoreo, impacto residual, acciones correctivas y responsable.

Estados de aula: OPEN → TRIAGED → INVESTIGATING → CONTAINMENT_REVIEW → RECOVERY_REVIEW → MONITORING → CLOSED, reapertura a INVESTIGATING si aparece evidencia. No sustituye flujo legal ni automatiza respuesta. Transiciones con expected_version, evidencia y reviewer. Si otro operador cambió versión, STALE; no sobrescribir. Si intenta salto OPEN→CLOSED, INVALID. Si falta referencia, REVIEW_REQUIRED. El programa es una máquina de estados en memoria; ledger de acciones posterior usa actualización condicionada real en SQLite. Para sistema multiusuario, controles transaccionales, permisos y append-only audit dedicados.

Registro de decisión: timestamp UTC, actor, versión del caso, decisión, evidencia, hipótesis, riesgo, owner, hora revisión, rollback. No confundir anotación con evidencia; una suposición debe etiquetarse. Si dos fuentes contradicen, mantener ambas, no corregir una sin explicación. Reapertura conserva historia.

Ejercicio: un analista propone cierre mientras otro registra impacto nuevo. Explicar cuál debe poder actualizar, cómo se rechaza edición obsoleta y por qué hace falta autorización además de versión.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con casos.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R835 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada a CSF 2.0; sustituye r2.
- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
