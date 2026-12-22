# Lección 37 — Detección defensiva de autenticación y autorización anómalas

[Índice](README.md) · [Anterior](36-correlacion.md) · [Siguiente](38-red-deteccion.md)

## Desarrollo técnico

No toda falla maliciosa ni éxito legítimo. Señal revisión: rechazos seguidos de éxito en ventana misma identidad/tenant. Otras: cambio rol sin ticket, denegaciones multitenant, acceso admin fuera JIT, agente desconectado. Eventos fabricados, no probar credenciales. auth.py denied t0,60,120 success200 →3; ventana20 ninguno. Cambio tenant/actor en success no correlaciona. Estado por clave, limpia al éxito, no ingesta/dedup/limitación memoria real. Definir origen autenticado, TTL/eviction; no email/IP solos (NAT compartido, servicio patrón propio). Umbral según escenario, no regla universal.

Triage fuente/reloj/identidad/ticket/MFA/scope/política; cruce tenant prioridad, aunque test planificado benigno. No bloqueo automático por umbral, DoS a legítimo y evidencia. Escalar, proteger logs, buscar contradicciones. En módulo 25 SOC profundiza. Prueba secuencia de mismo actor pero distinto tenant y eventos fuera de ventana. Un éxito después de múltiples fallos puede ser usuario recuperado, no demostrar incidente; corroborar acción posterior aprobada. Detección debe registrar qué regla versión y evidencia produjeron match.

## Práctica y evidencia

- [Laboratorio 10: auth](laboratorios/10-auth.md) · [Código](codigo/auth.py)
- [Laboratorio 08: dedup](laboratorios/08-dedup.md) · [Código](codigo/dedup.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R708, R709, R752, R693 en el [catálogo de fuentes](../../docs/referencias.md).
