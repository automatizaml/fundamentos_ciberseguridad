# 03. SIEM mínimo viable para una pyme tecnológica

[Índice del módulo](README.md) · [Código relacionado](codigo/cobertura.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de siem mínimo viable para una pyme tecnológica. **Prerrequisito:** M24 y M25.

Antes de comprar RAM o activar módulos, elegir cinco preguntas: ¿un administrador alteró un permiso de tenant?, ¿una copia falló?, ¿cambió configuración crítica?, ¿hay denegaciones anómalas?, ¿perdimos telemetría? Cada pregunta debe tener fuente, ID de activo, periodo, prueba positiva/negativa, dueño y plazo. Sólo entonces elegir producto.

Nginx observa conexión HTTP, aplicación conoce decisión de negocio, PostgreSQL conoce transacción, host conoce procesos y archivos. Fuente cercana al control suele ser evidencia más útil. Wazuh en host no sustituye instrumentación de Firmatraza ni auditoría de RLS; IDS perímetro no conoce permiso de recuperación RAG.

Cobertura = hipótesis observables con prueba positiva / hipótesis esperadas. Publicar denominador y criterio. Canario confirma parte del trayecto; no garantiza todos los tipos. Fuentes no instaladas son desconocidas; comprobadas ausentes son ciegas. Una persona puede operar horario hábil con escalamiento, no prometer SOC 24x7 sólo por instalar.

Costos: VPS, almacenamiento, banda, snapshots, operadores, tuning. Agentes en tres servidores y SIEM no convierten automáticamente empresa en MSSP. Separación tenant desde primer evento. Piloto interno de un tenant ficticio, medir EPS en staging, ajustar presupuesto y agregar de uno en uno.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a cobertura.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R797 — [Wazuh 4.14 Architecture](https://documentation.wazuh.com/4.14/getting-started/architecture.html). Arquitectura clásica y puertos.
- R799 — [Wazuh 4.14 Quickstart](https://documentation.wazuh.com/4.14/quickstart.html). Estimaciones por agentes y guía.
- R829 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada con gestión de riesgos.
