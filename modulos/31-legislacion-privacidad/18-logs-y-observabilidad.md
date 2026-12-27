# 18 · Logs, observabilidad y privacidad

Registrar todo puede empeorar seguridad. Un log persistente puede contener contraseñas, JWT, enlaces mágicos, cuerpo de documentos, RUT, correos y prompts. Es otro sistema de datos, con lectores, retención, transferencias y copias propias.

Adoptar esquema por lista permitida: fecha UTC, tipo, correlación aleatoria, tenant interno cuando sea necesario, resultado y servicio; evitar cuerpo completo. Una correlación estable puede ser dato personal si vincula a una persona. Usar separación de auditoría y diagnóstico, acceso controlado, integridad y tiempo sincronizado. No confundir anonimización con ocultar texto en una interfaz mientras subsiste en origen.

Ejemplo: al firmar, no registrar el OTP; guardar identificador de desafío, estado, intento permitido, instante, versión de política y referencia al documento vinculado. Un registro de éxito prueba que el sistema registró un hecho; no demuestra por sí solo identidad, intervención humana ni voluntad. Correlacionar con evidencia adicional protegida.

El borrado de logs requiere balance: retención limitada y justificada, deber legal o contractual de conservación, suspensión puntual de borrado si investigación autorizada, reglas para exportación y proveedores. Evitar un único plazo para todas las clases de información.

[L17](laboratorios/L17-logs.md) crea evento a partir de un conjunto cerrado de campos y descarta contenido sintético. Ejecutar prueba negativa con nested payload. En producción, verificar que Nginx, FastAPI, librerías de trazas y APM no duplican datos fuera de esta capa.
