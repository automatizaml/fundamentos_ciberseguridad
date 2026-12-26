# 04 · Gobierno, responsabilidades y las líneas de aseguramiento

**Competencia:** distinguir el responsable de operar un control del responsable de decidir el riesgo.

El gobierno establece dirección, delega autoridad y exige rendición de cuentas. La gestión implementa decisiones y se coordina con recursos reales. La seguridad no es propiedad exclusiva de un CISO; es responsabilidad distribuida bajo reglas explícitas. Un comité de riesgo no opera cada control y un encargado técnico no adquiere por defecto autoridad para aceptar cualquier pérdida empresarial.

## Roles, no organigramas obligatorios

- Dueño de proceso: responde por el desempeño de la actividad.
- Dueño de activo: mantiene criterios de uso, clasificación y custodia.
- Dueño de riesgo: responde por evaluación, tratamiento y escalamiento del escenario.
- Dueño de control: responde por diseño y funcionamiento; un operador ejecuta tareas.
- Aseguramiento: revisa independientemente cuánto se puede confiar en la evidencia.
- Dirección: aprueba apetito, prioridades, recursos y excepciones dentro de su competencia.

En equipos pequeños una persona puede ocupar varios roles. El conflicto se vuelve relevante cuando la misma persona prepara el cambio, lo autoriza, lo ejecuta y prueba su propia efectividad sin revisión. Una mitigación es una segunda revisión documentada, evidencia automática, separación lógica, acceso temporal y revisión externa proporcional. No inventes un departamento que la pyme no tiene.

## RACI aplicado a restauración

R es quien ejecuta; A responde por la decisión final; C es consultado; I informado. Conviene un A identificable por decisión, no necesariamente uno por sistema entero.

| Decisión | Dirección | Dueño nómina | TI | Revisor |
|---|---|---|---|---|
| Definir fecha límite y tolerancia | C | A/R | C | I |
| Diseñar plan de restore | I | C | A/R | C |
| Autorizar retorno a operación | A | R | C | C |
| Evaluar evidencia del ejercicio | I | C | C | A/R |

Distingue delegación normal de escalamiento de excepción. Si falla la prueba y el dueño de TI está ausente, ¿quién declara contingencia?, ¿quién puede autorizar acceso de emergencia?, ¿quién revoca después? Una lista con cargos y suplencias verificables, no nombres de aula tratados como cuentas reales, permite ensayar durante un tabletop.

## Uso de las tres líneas

Primera: operación y gestión de riesgos incorporadas al negocio; segunda: funciones de supervisión, metodología y desafío; tercera: aseguramiento independiente. Es un modelo de gobierno, no una instrucción de crear tres equipos. Si un asesor externo implementó un control, declara qué parte de la revisión no es independiente. El módulo 29 enseña evidencia y criterios; reutilízalos.

**Práctica:** completa [RACI](plantillas/02-raci.csv) para crear una política, aprobar cambios, ejecutar backups, probar restauración y aceptar riesgos. No asignes A a un script ni a un proveedor sin autoridad contractual. Simula vacaciones del único administrador y detecta una decisión sin suplente.
