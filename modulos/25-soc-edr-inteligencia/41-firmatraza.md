# Lección 41 — Caso Firmatraza: SOC de firma, autorización y evidencias documentales

[Índice](README.md) · [Anterior](40-privacidad.md) · [Siguiente](42-deepquery.md)

## Desarrollo técnico

Arquitectura ficticia: app firma multi-tenant, DB RLS, storage privado, correo transaccional, worker y proxy. Señales prioritarias: acceso a documento permitido cuando política independiente esperaba denegar; cambio de rol/policy no aprobado; fallo de integridad o workflow; anomalía de sesión; ausencia audit/canario; backup sin restore. Un usuario que falla OTP, reabre enlace o retoma flujo móvil no prueba fraude. Identidad (mail/OTP/magic link) no reemplaza consentimiento y autorización de firma; no registrar OTP/token/link, RUT, documento o correo en plataforma SOC. Proteger eventos de firma y evidencia en dominio de custodia separado, no emitir documento a SIEM. No demostrar validez jurídica por log.

Regla del fixture unexpected_allow tiene ta caso a, expected_deny benigno, tb distinto scope. Contextualizar política versión, tenant servidor, actor_ref, id evento y referencia segura. P1 revisión si evidencia de cruce confirmada e impacto alto; antes intervención delimitar alcance y owner, preservar evidencia, coordinar disponibilidad. Si falso positivo por test autorizado, documentar y retest; no ajustar RLS para reducir alerta. CTI para dependencias y sesiones: relacionar advisories con versiones realmente instaladas, no buscar datos de clientes. Triage sin tocar plataforma real. SLA diferenciar horario atención y escalamiento urgente de incidentes. Plan de continuidad: gestión de evidencia independiente, canales alternativos, pruebas restore M23.

## Práctica y evidencia

- [Laboratorio 25: fixture_replay](laboratorios/25-fixture_replay.md) · [Código](codigo/fixture_replay.py)
- [Laboratorio 12: correlacion](laboratorios/12-correlacion.md) · [Código](codigo/correlacion.py)
- [Laboratorio 31: privacidad](laboratorios/31-privacidad.md) · [Código](codigo/privacidad.py)
- [Laboratorio 27: decision](laboratorios/27-decision.md) · [Código](codigo/decision.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R756, R790, R794 en el [catálogo de fuentes](../../docs/referencias.md).
