# Regresión: cómo leer una prueba

Las 151 entradas independientes de fixture contienen argumentos y resultado esperado. Cada una crea un método unittest; las 7 pruebas de bordes se escriben explícitamente. Al cambiar una regla, fijar primero el oráculo y describir su razón, no cambiar esperado solamente para ocultar una regresión.

- **L05:** base futura en régimen actual => HOLD; candidato no declara licitud.
- **L09/L15:** misma identidad ficticia en tenants diferentes -> proyección separada; entrada SQL literal no altera consulta.
- **L12:** backup en memoria real -> reconciliación por clave compuesta.
- **L24:** conocimiento/alerta/gestión separados; las horas transcurridas se calculan UTC, fechas corridas solo referencia.
- **L27/L28:** cambio de datos o ancla detectado; no atribuimos identidad.
- **L29/L30:** referencia expirada o manifiesto cambiado bloquean.
- **L31/L33:** requisito desconocido o documento no autorizado no pasan.
- **L34:** evidencia local no equivale a preparación productiva.

```bash
python3 -m unittest discover -s tests -v
python3 codigo/demo.py L24-relojes
python3 codigo/demo.py L31-dt
```

Ningún test llama servicios ni lee datos fuera de fixtures. Los resultados de ensayo de relojes no son asesoramiento jurídico sobre cómputo. La función de demo usa lista cerrada de operaciones. No exponerla como endpoint.
