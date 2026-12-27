# 31 · SLI, SLO y presupuesto de error

SLI es medida, SLO objetivo y SLA compromiso contractual (distinción del módulo 30). Para 10.000 requests elegibles, 99,9% implica 10 fallos permitidos; si 9.980 son buenos, 20 fallos consumen presupuesto al doble (burn=2). El modelo app/ops.py calcula ratio y burn; total=0 se devuelve NO_DATA, 100% objetivo con error permitido cero no produce división ficticia.

Disponibilidad desde perspectiva usuario no se mide sólo por proceso up. Un sistema puede servir 200 con documento incorrecto; definir bueno según éxito autorizado, tiempo y consistencia. No incluir denegaciones esperadas de seguridad como errores del servicio; tampoco excluir arbitrariamente 5xx y timeouts. Las métricas de aula no distinguen todos los endpoints. Para producción diseñar sondas sintéticas privadas, counters por operación de cardinalidad limitada, histogramas, registros de fallos y tiempos de backup.

Ejemplo de ventana: objetivo mensual, alertas rápidas con tasa de burn multi-ventana y mínimo volumen; revisiones semanales y forecast de presupuesto. No alertar por 1 error de 1 petición como igual a 1000 fallos sostenidos; una filtración cross-tenant puede ser material con un único caso. SLO de fiabilidad no sustituye severidad de seguridad.

Laboratorio L23: fixtures 9980/10000 => BREACH, recuperación ficticia RTO/RPO, gate pendiente. No se trata de mediciones reales de rendimiento.
