# Plantilla 01 — Autorización y reglas de compromiso

Modelo original no vinculante del curso. Completar exclusivamente con datos sintéticos si se sube al repositorio; para un encargo real se requiere revisión de facultades, contratos y normativa, y almacenamiento privado autorizado. Este archivo no es autorización.

| Campo | Valor de ejemplo / pendiente |
|---|---|
| Evaluación | LAB13-001 |
| Revisión y estado | v1 / borrador |
| Objetivo | Examen de portal ficticio y verificación de configuración/efectos |
| Responsable del sistema | rol-ficticio-propietario |
| Responsable de seguridad | rol-ficticio-seguridad |
| Evaluador | evaluador-a |
| Ventana | inicio UTC ____ / fin UTC ____ (semiabierta) |
| Método autorizado | examinar fixtures, ejecutar casos propios A–Q acotados |
| Evidencias | IDs, estados, conteos, digest; no documentos ni secretos |
| Canal de parada | canal-ficticio, no contacto real |
| Recuperación | cerrar servidor y base de aula, restaurar fixture; conservar evidencia no sensible según acuerdo |
| Aprobaciones | responsable ___ seguridad ___ fecha ___ (en aula, solo simulación) |

## Activos y acciones

| ID | Ambiente | Acción permitida | Condición |
|---|---|---|---|
| portal-lab | fixture propio | examinar | build acordada |
| http-lab | VM propia | GET fijos de código | solo servidor efímero de script |
| bd-lab | SQLite memoria | prueba función propia | datos sintéticos únicamente |
| prod-ficticia | excluido | ninguna | prevalece |
| terceros | excluido | ninguna | prevalece |

## Límites y stop

- Sin destinos externos, escaneo, captura, carga, credenciales, datos reales o cambios a sistemas. 3 solicitudes HTTP por perfil ejecutado, secuenciales, timeouts acotados del harness.
- Si autorización cambia, entorno no coincide, salud se degrada, evidencia contiene dato inesperado o tiempo se agota: detener, no ampliar, escalar.
- Registrar revisión nueva y aprobación independiente antes de cualquier nuevo objeto/método.
- Responsables de respuesta y aviso según procedimiento; el evaluador no publica información.
- Retención y eliminación autorizada: ___; accesos: ___; verificación: ___; método de entrega: ___.

**Criterio de salida:** autorización válida, preflight, ejecución con límites, evidencia y limpieza, revisión y cierre.
