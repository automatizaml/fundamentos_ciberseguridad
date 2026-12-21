# Lección 36 — Incidentes cloud: credenciales, configuración, snapshots y contención

[Índice](README.md) · [Anterior](35-costos.md) · [Siguiente](37-aws.md)

Un incidente cloud puede involucrar principal, rol, token CI, cuenta, configuración pública, snapshot compartido, data-plane o host. Primero autoridad y alcance, hechos y tiempo, riesgo de propagación, continuidad y evidencias disponibles. Activa plan de respuesta, no ejecutar scripts masivos ni eliminar recursos como primera reacción. Si sospecha credencial expuesta, coordina revocación/rotación y revisar sesiones/roles relacionados, logs de llamadas API, cambios de recursos, acceso a datos y límites de cobertura. No copiar valores de claves ni tokens a chats. Un evento de control no demuestra lectura de datos si no hay data-event habilitado; no afirmar ausencia de acceso sin evidencia.

Tabla de ejemplo:
| Hecho ficticio | Hipótesis | Evidencia |
|---|---|---|
| regla DB cambió | cambio autorizado o cuenta comprometida | identidad, ticket, evento API y policy |
| token expuesto | posible uso indebido | ID/version, ventana, audit y scope |
| alerta 502 | despliegue/falla/actor | digest, health, red y logs |
| snapshot compartido | acceso inesperado | permisos efectivos, key policy y audit |

Contención depende del activo: restringir autoridad y ruta con canal aprobado, preservar evidencia, restaurar en entorno conocido, revisar credenciales auxiliares, retest positivo/negativo y notificar conforme a procedimiento/legal cuando aplique. No improvisar bloqueo que impida recuperación. Si cuenta/IdP comprometidos, usar ruta emergencia custodiada y soporte oficial. Define RACI de proveedor vs cliente. El modelo incidente retorna ESCALAR si no alcance/autorización, PRESERVAR_EVIDENCIA o CONTENCION_PENDIENTE según estado, RECUPERACION_PENDIENTE hasta retest. No ejecuta remediación real ni prescribe tiempo legal.

## Práctica y evidencia

- [Laboratorio 31: incidente](laboratorios/31-incidente.md) · [Código](codigo/incidente.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R688, R657, R689 en el [catálogo de fuentes](../../docs/referencias.md).
