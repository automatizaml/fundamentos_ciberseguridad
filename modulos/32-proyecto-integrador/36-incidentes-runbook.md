# 36 · Respuesta a incidentes, responsabilidades y comunicación

El reloj empieza cuando se conoce el incidente conforme a norma aplicable, no cuando comité termina reunión. El módulo 31 desarrolló rutas legales ANCI, cliente y privacidad; verificar aplicabilidad real y versión. No confundir 72h actualización ANCI con alerta temprana ni con futuras reglas de privacidad. Nunca enviar reportes desde laboratorio.

Procedimiento: registrar conocimiento, hora/zona, fuente y hechos; escalar dueño; analizar alcance y riesgo a personas; contener con autorización y mínimo impacto; preservar evidencia; erradicar causa y validar; recuperar mediante cuarentena/retención; comunicar rutas candidatas y registrar acuses simulados; revisar causa y retest. Evitar conclusiones de autoría basadas en un IP o credencial.

Modelo ops.incident: detected→triaged→contained→recovered→reviewed; false_positive posible desde triaged. Rechaza omitir pasos o sin dueño. Es ayuda de aula, los incidentes reales tienen actividades paralelas y estados de incertidumbre; no bloquea una acción urgente autorizada. En particular, reporte puede requerirse en paralelo a investigación.

Tabletop: alteración ciphertext, 5xx, posible alcance tenant A. Mantener servicio B si aislamiento demostrable; evaluar impacto y decidir detener A/servicio según hechos, sin acciones reales. Preservar snapshot y anclas; no abrir documentos de clientes por curiosidad. [Runbook](runbooks/05-incidente.md).
