# Lección 04 — UTC, NTP, chrony, reloj monotónico y reconstrucción de cronologías

[Índice](README.md) · [Anterior](03-eventos.md) · [Siguiente](05-journald.md)

## Desarrollo técnico

Una hora sin zona no representa instante universal. 07:00-03:00 y 10:00Z equivalen con offset explícito. Hora legal cambia con reglas de zona; persistir UTC más datos de origen necesarios. Para duración usa monotónico, no reloj civil: corrección NTP puede retroceder hora. Monotónico válido dentro de mismo dominio, no fecha comparable entre hosts. NTP estima offset y delay; asimetría de rutas introduce incertidumbre. Chrony distingue fuentes seleccionadas, offset, frecuencia y dispersión; fuente seleccionada no implica error cero. Consultar tracking y sources en host propio; no cambiar reloj durante investigación.

A registra 10:00:00.100Z offset +100ms incertidumbre ±50ms: corregido [09:59:59.950,10:00:00.050]. B registra 10:00:00.080Z offset 0 ±50: [10:00:00.030,10:00:00.130]. Intersección; no hay orden inequívoco. reloj.py representa intervalos; A antes B sólo si superior A menor que inferior B. Parent/child, transacción y secuencia pueden resolver causalidad. Nunca reescribas cronología para hipótesis. Conserva boot ID, secuencia, event-time y recepción. Salud debe alertar ausencia sincronización, offset excesivo y saltos, tolerancias acorde ventanas. Para Chile TZ America/Santiago, no hardcodear -03. Desfase puede romper autenticación o TLS, no sólo gráficos.

## Práctica y evidencia

- [Laboratorio 03: reloj](laboratorios/03-reloj.md) · [Código](codigo/reloj.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R697, R698, R699 en el [catálogo de fuentes](../../docs/referencias.md).
