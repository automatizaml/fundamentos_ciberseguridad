# Lección 17 — De EDR a XDR: integración de identidad, correo, endpoint, cloud y aplicaciones

[Índice](README.md) · [Anterior](16-herramientas.md) · [Siguiente](18-hunting.md)

## Desarrollo técnico

XDR asocia alertas y evidencia de varios dominios según conectores, licencia y reglas. Puede unificar incidentes, hunting y respuesta, pero no es automáticamente SIEM general ni sustituye auditoría de negocio. La calidad depende de sensores, mapeo y permisos. Un flujo de identidad→endpoint→aplicación puede compartir session ID o actor resuelto; correo→documento→evento no implica que una persona sea atacante. No correlacionar sólo por IP o proximidad temporal: NAT, cuentas compartidas, proxies, relojes y retries generan colisiones. Correlacion.py usa tenant+session+actor exactos, distinta fuente y dirección temporal con ventana300s; dos eventos de distinto tenant no enlazan. Son campos fabricados, no representan identificadores nativos de productos.

~~~text
identidad   endpoint    correo    cloud     SaaS
    |          |           |        |         |
    +---- eventos con contexto y alcance -----+
                          |
                 agrupación de alertas
                          |
              hipótesis + evidencia + caso
                          |
              decisión revisada y retest
~~~
Un detector puede emitir alerta sobre comportamiento benigno; agregar alertas correlacionadas no multiplica automáticamente confianza: dos reglas derivadas de misma fuente no independientes. Registra independencia, fuente primaria, contradicciones y missing. Un SaaS debe enviar evidencia de decisiones con tenant confiable; XDR corporativo no comprende RLS por sí. Evaluar conectores salientes, residencia/retención, scope y responsabilidad. Prueba cross-tenant negativo y una correlación que falla aunque haya misma IP. No usar endpoints reales.

## Práctica y evidencia

- [Laboratorio 12: correlacion](laboratorios/12-correlacion.md) · [Código](codigo/correlacion.py)
- [Laboratorio 14: agrupacion](laboratorios/14-agrupacion.md) · [Código](codigo/agrupacion.py)
- [Laboratorio 15: hipotesis](laboratorios/15-hipotesis.md) · [Código](codigo/hipotesis.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R763, R766, R767, R756 en el [catálogo de fuentes](../../docs/referencias.md).
