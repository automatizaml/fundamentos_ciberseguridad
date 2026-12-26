# Lección 21 — Investigación: hipótesis alternativas y calidad epistemológica

[Índice](README.md) · [Anterior](20-agrupacion.md) · [Siguiente](22-evidencia.md)

## Desarrollo técnico

Una investigación no busca confirmar a toda costa una sospecha; intenta distinguir explicaciones con evidencia positiva, negativa y faltante. Caso: permiso cambiado fuera de ventana. Hipótesis A cambio autorizado pero ticket tardío; B cambio accidental; C acción no aprobada. Evidencia: evento autoridad y versión; aprobación de dueño; resultado de consulta; timeline/identidad; salud del sensor. Una señal contraria (ticket válido o reloj desfasado) exige revisar; no descartar por confianza inicial. Datos ausentes UNKNOWN. Hipotesis.py retorna REVIEW_CONTRADICTION si cualquier contradicción; SUPPORT+UNKNOWN INCOMPLETE; puro SUPPORT "SUPPORTED_NOT_CONFIRMED": una prueba favorable no basta para declarar incidente. No calcula probabilidad Bayes ni pesos.

Matriz de análisis: pregunta, qué esperaría si hipótesis verdadera, qué observaría si falsa, fuente autorizada, resultado y alternativa. Ejemplo error 403 tras release: puede ser control correcto, regresión o caso de intento indebido; comparar fixture de política y ticket, no ampliar permisos para callar alerta. Para investigación de identidad, usar datos minimizados y fuente de autoridad, no actor en mensaje libre. Para temporal, incertidumbre y secuencia M24. Comunicar confianza y límites: "se observó X con fuente Y, falta Z, hipótesis no confirmada". Evitar conclusiones sobre intención. Decidir siguiente paso de investigación de menor impacto. La contención propuesta se evalúa separadamente de la conclusión.

## Práctica y evidencia

- [Laboratorio 15: hipotesis](laboratorios/15-hipotesis.md) · [Código](codigo/hipotesis.py)
- [Laboratorio 16: evidencia](laboratorios/16-evidencia.md) · [Código](codigo/evidencia.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R756, R759, R760 en el [catálogo de fuentes](../../docs/referencias.md).
