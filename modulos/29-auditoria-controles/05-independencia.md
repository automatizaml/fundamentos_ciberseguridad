# 05. Independencia, ética y autorización

[Índice](README.md)

**Objetivo: delimitar rol evaluador, owner y responsables.**

## Desarrollo

La autorización define activos, entorno, tenant, método, periodo, responsables, restricciones y punto de detención. Que el repositorio sea público o un usuario administrador otorgue acceso a un proyecto no autoriza evaluar servidores reales ni cuentas de clientes. Las pruebas de esta unidad se limitan a fixtures y SQLite de aula. Toda acción de cambio requiere aprobación independiente y rollback. No solicitar secretos de producción; consumir evidencia minimizada por canal privado autorizado.

El laboratorio scope evalúa un contrato de plan: owner distinto de reviewer, approved True, expiración no alcanzada y coincidencia environment/tenant/asset/method. Si el tenant difiere, OUT_OF_SCOPE; si expiró, EXPIRED. PLAN_ONLY tampoco es autorización real: un dict no demuestra identidad ni consentimiento. Conservar documento aprobado y verificación formal. 

Una auditoría realizada por propietario de la app puede tener sesgo; separar diseño, prueba y aprobación; si no hay otro independiente, declarar autoevaluación y limitar afirmaciones. No alterar evidencia tras falla. Mantener comunicación no culpabilizante, sin nombres personales en informe público; atribuir acciones correctivas a roles.

## Práctica y referencias

Ejercicio: redactar alcance de VM ficticia y probar actor autoaprobador, método fuera y caducidad. Referencias NIST 800-115 e ISO 19011 ficha pública.

[Fuentes oficiales](referencia/fuentes.md).
