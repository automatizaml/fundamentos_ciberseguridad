# 01. SIEM: de la telemetría a la decisión

[Índice del módulo](README.md) · [Código relacionado](codigo/eventos.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de siem: de la telemetría a la decisión. **Prerrequisito:** M24 y M25.

Un SIEM (Security Information and Event Management) convierte señales dispersas en un conjunto consultable y operativo para seguridad. Una organización puede tener 100 aplicaciones emitiendo logs perfectos pero no saber cuál explica una alerta. No es sinónimo de recolector, dashboard ni IDS: integra ingestión, normalización, búsqueda, correlación, almacenamiento, acceso y operación. No crea evidencia donde no existe. M24 introdujo observabilidad y M25 triage; esta unidad trata el recorrido real de los datos.

**Evento:** una API denegó acceso. **Alerta:** una regla encontró un patrón. **Caso:** expediente que vincula evidencias, hipótesis, responsables. **Incidente:** se cumplió criterio de impacto o amenaza definido. Una respuesta HTTP 403 puede ser un control funcionando, sesión vencida, error de cliente o actividad deliberada. No contar todos los 403 como incidentes.

El SIEM centralizado mejora búsqueda y preservación frente a fallo de un host, pero se vuelve activo de alto valor: conoce rutas, identidades, patrones y posiblemente datos personales. Se requiere separación de administración, identidad de fuentes, TLS, retención y recuperación; no basta firewall. Si el SIEM falla, la aplicación debe seguir operativa y existir aviso independiente de pérdida de visibilidad.

Ejemplo: Firmatraza registra decisión de autorización sobre documento, Nginx registra request_id y host emite FIM. Vincular bajo tenant, identidad del servicio y ventana; no por compartir IP solamente. Si regla coincide pero indexer rechaza por tipo incorrecto, el control operativo falla.

**Comprueba:** dibuja cadena evento → recolección → normalización → regla → indexación → consulta → caso. Identifica un fallo por flecha y cómo observarlo.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a eventos.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R797 — [Wazuh 4.14 Architecture](https://documentation.wazuh.com/4.14/getting-started/architecture.html). Arquitectura clásica y puertos.
- R798 — [Wazuh 4.14 server](https://documentation.wazuh.com/4.14/getting-started/components/wazuh-server.html). Componentes del manager.
- R829 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada con gestión de riesgos.
