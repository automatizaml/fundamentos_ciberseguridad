# 02 · Riesgo, amenaza, exposición, vulnerabilidad, incidente e impacto

**Competencia:** usar términos sin confundir causas, estados y consecuencias.

## Anatomía de un evento

Un activo es algo que contribuye a los objetivos: la base de datos, la competencia de una persona, las relaciones contractuales, el procedimiento de recuperación o una clave de firma. Una amenaza es una fuente o circunstancia capaz de causar daño. Una vulnerabilidad es una debilidad que puede facilitar un evento. Una exposición es la condición que hace alcanzable o relevante esa debilidad. Un incidente es un evento ocurrido que afecta o amenaza la seguridad. El riesgo es prospectivo: la incertidumbre acerca de lo que puede ocurrir y cómo repercutiría. El impacto es una consecuencia, y puede crecer o cambiar con el tiempo.

| Observación | Clasificación | Qué falta para estimar el riesgo |
|---|---|---|
| Una dependencia tiene una falla reportada | Debilidad potencial | versión efectiva, accesibilidad, relevancia |
| Un endpoint devuelve datos de otro cliente en un fixture | Falla demostrada de control en el fixture | contexto real autorizado, alcance, efecto |
| Un administrador puede exportar todos los documentos | Exposición por privilegio, quizás necesaria | finalidad, supervisión, segregación |
| Un proveedor anuncia indisponibilidad | señal/evento | ventana, servicios dependientes, pérdida |
| Se conoce la fecha límite para pagar remuneraciones | restricción del objetivo | proceso alternativo y tiempo disponible |

La misma observación produce distintos riesgos según contexto. Un reporte de prueba local no acredita que hubo un incidente real. Una vulnerabilidad sin explotación observada no tiene probabilidad cero. Un parche instalado no garantiza que el control sea eficaz.

## Riesgo inherente, actual/residual y objetivo

Para enseñar, se fija un contrafactual: riesgo inherente suponiendo ausencia de los controles específicos que estamos comparando, manteniendo constantes el negocio y condiciones de entorno. Esta línea base tiene que describirse; quitar imaginariamente toda tecnología y gobernanza no es un escenario comparable. El riesgo actual o residual se evalúa incorporando controles existentes y evidencia. El riesgo objetivo es el nivel esperado tras acciones futuras. No se marca como residual actual mientras solo existe una promesa.

Ejemplo: probabilidad anual de un error de envío de 20% sin revisión, 8% estimada con verificación actual, 2% como objetivo con validación automatizada. Impacto por evento CLP 4 millones. En un modelo Bernoulli simplificado (máximo uno por año), las pérdidas esperadas son CLP 800 mil, 320 mil y 80 mil respectivamente. Son hipótesis, no mediciones. Si se esperan eventos repetidos, hay que cambiar el modelo.

La incertidumbre tiene dos fuentes: variabilidad aleatoria (ocurre o no, magnitud variable) y conocimiento incompleto (no sabemos bien la frecuencia). Las acciones para reducirlas no siempre coinciden: un experimento puede mejorar nuestra estimación sin alterar por sí solo el proceso.

## Redactar de forma causal

«Por posibilidad de errores en la asociación entre documento y destinatario durante el despacho, un documento podría quedar visible para una organización no autorizada, afectando confidencialidad y obligaciones del servicio». Aquí aparecen causa, evento e impacto. «Falta MFA» es una condición o hallazgo, no la descripción completa del riesgo.

**Práctica:** toma una alerta CVSS de aula del módulo 15. Redacta tres escenarios distintos según el activo, y separa riesgo actual de objetivo. Responde: ¿qué evidencia cambiaría más tu estimación? Contrasta con [NIST SP 800-30 Rev. 1](referencia/fuentes.md#r917).
