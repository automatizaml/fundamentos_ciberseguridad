# 31 · Ejercicios de continuidad: tabletop, walkthrough, restore y ensayo integral

**Competencia:** diseñar ejercicios escalonados con criterios y evidencia, sin arriesgar producción.

Un tabletop es una conversación estructurada ante un escenario simulado; evalúa comprensión, coordinación, autoridad y lagunas del plan. Un walkthrough recorre procedimiento y confirma disponibilidad de recursos sin ejecutarlo completamente. Un ensayo de restore recupera copias y comprueba datos en entorno aislado. Un ejercicio integral combina personas, dependencias, alternativas, capacidad y retorno en ambiente representativo autorizado. No confundir participantes reunidos con control validado.

## Diseño de ejercicio

- Objetivo: «demostrar restauración y operación mínima de portal sintético en 4 h, RPO 15 min, sin acceso indebido».
- Alcance: ambiente de staging independiente, fixture, ventana y roles. Nada de producción.
- Precondiciones: copias de aula, infraestructura de destino, verificación de aislamiento y procedimiento de cierre.
- Estímulo: evento inventado, reloj simulado o real identificado.
- Oráculos: resultado esperado y forma de observarlo (integridad, tenant, capacidad, evidencia).
- Abort conditions: dependencia real, riesgo de afectar datos/personas, permisos no aprobados, alcance ambiguo.
- Recuperación: limpieza del sandbox propia autorizada, conservar solo evidencia sintética.
- Evaluación: tiempos por fase, PASS/FAIL/PARTIAL/UNKNOWN/NA por criterio, desviación, lecciones, dueño y fecha.

## Inyectores de caso ficticio

| Momento simulado | Condición presentada | Pregunta |
|---|---|---|
| T0 | servicio no disponible | ¿quién declara contingencia? |
| T+20 min | operador principal no disponible | ¿existe suplencia autorizada? |
| T+40 | copia de DB anterior a objetos | ¿cómo validar consistencia? |
| T+70 | servicio básico responde | ¿se permite retorno? |
| T+100 | falla prueba negativa tenant | ¿quién mantiene HOLD? |
| T+150 | datos reconciliados | ¿qué evidencia exige dueño? |

No describe un ataque real ni ejecuta una emergencia. Sirve para evaluar decisión. El ejemplo debe fallar si un criterio crítico no pasa, aunque RTO técnico esté cumplido. Distingue observaciones del simulador y tiempos cronológicos verdaderos.

## Informe después del ejercicio (AAR)

Registra objetivo vs observado, decisiones, supuestos, qué ayudó y qué impidió avance, acciones correctivas y retest. Una prueba exitosa en escenario reducido no extiende cobertura a todos. Si la carga y personas fueron ficticias, declara que no demuestra operación real. Define nivel de ejercicio y qué queda pendiente.

**Práctica:** [ejercicio](laboratorios/L27-ejercicio.md) y [plantilla](plantillas/11-ejercicio.csv); simular FAIL crítico, datos ausentes y PASS completo de caso ficticio. Contrasta con [NIST SP 800-184](referencia/fuentes.md#r924).
