# Lección 03 — Roles SOC, RACI, escalamiento y turnos

[Índice](README.md) · [Anterior](02-modelos.md) · [Siguiente](04-workflow.md)

## Desarrollo técnico

Nivel 1 valida datos, clasifica y deriva según runbook; nivel 2 investiga entorno, evalúa hipótesis y alcance; ingeniería detección versiona reglas y pruebas; CTI analiza fuentes y relevancia; respuesta a incidentes coordina contención y recuperación; propietarios del sistema deciden impactos y continuidad. Equipos pequeños combinan roles, pero segregación de aprobación para acciones de alto impacto sigue necesaria. RACI asigna Responsable ejecutor, Accountable aprobador, Consulted consultado, Informed informado. Un administrador no tiene autorización ilimitada por ser técnico.

Ejemplo hipotético: alerta de cambio de política en servicio documental. Analista A valida, dueño aplicación confirma ticket, responsable de seguridad aprueba propuesta, otro operador la ejecutaría según procedimiento (no se ejecuta aquí), custodio preserva evidencia. Notificación a cliente/autoridad sólo por responsable designado bajo obligaciones aplicables. Evita pedir a persona que cierre caso causado por su propio cambio sin revisión. El modelo casos.py exige evidencia y reviewer distinto de actor para ciertos cierres. No acredita autenticación real; las identidades del fixture son strings. Define escalamiento por criticidad y edad, no sólo severidad de regla. Entrega de turno: casos activos, próximas acciones, evidencias pendientes, alcance, dueño, próxima revisión. No entregar credenciales. Un operador que no recibió aviso requiere alternativa de contacto; documentar fallas de canal y atención.

## Práctica y evidencia

- [Laboratorio 02: casos](laboratorios/02-casos.md) · [Código](codigo/casos.py)
- [Laboratorio 27: decision](laboratorios/27-decision.md) · [Código](codigo/decision.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R759, R756, R758 en el [catálogo de fuentes](../../docs/referencias.md).
