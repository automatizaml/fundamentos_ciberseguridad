# 02 · Requisitos, límites y criterios de aceptación

Un requisito útil tiene sujeto, condición, acción y oráculo. «Alta seguridad» es aspiración; «un usuario autenticado de tenant B que solicita ID de A obtiene 404 y ningún contenido; A sí puede obtenerlo» es criterio reproducible. Establece objetivo operativo separado de obligación legal.

**Alcance:** API JSON, usuarios ficticios con tres roles, sesiones opacas, documentos de texto acotados con versiones, supresión lógica, intención de firma simulada, recuperación lexical filtrada, bitácora, evidencia y restore. No incluye PDF real, frontend de firma, MFA/SSO, email transaccional, antivirus, LLM, almacenamiento de objetos, clusters HA, facturación o datos personales. Esas integraciones requieren controles específicos y se diseñan para staging. No confundir un prototipo con producto.

| Requisito | Oráculo local | Extensión de producción |
|---|---|---|
| autenticación | token aleatorio, hash, expiración, revocación | IdP, MFA, recuperación de cuenta, antifraude |
| tenant | consulta compuesta y negativos | PostgreSQL RLS nativa + pool + backup + cola |
| integridad | AES-GCM y CAS de versión | KMS/HSM, rotación, retención y evidencia independiente |
| disponibilidad | fallos controlados, snapshot consistente | RTO/RPO medidos, réplicas y restore fuera del host |
| privacidad | filtro antes de recuperación y supresión lógica | ciclo de vida completo, encargados y derechos |

El operador del laboratorio no debe cargar datos reales, ejecutar exploración externa ni probar en servidores de clientes. El CLI de inicialización crea usuarios y contraseñas aleatorias solamente locales; no se publican. La red real que se prueba es loopback con puerto efímero TLS.

Una aceptación técnica debe definir versión del software, ambiente, fecha, identidad de quien observa, escenario, entrada y resultado. No basta el informe de test: asociar el hash de artefacto a la ejecución. Registrar en [plantillas](plantillas/README.md).
