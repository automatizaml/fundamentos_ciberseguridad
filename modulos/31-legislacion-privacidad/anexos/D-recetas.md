# Recetas de diagnóstico (decisión, evidencia, retest)

Usar síntomas en simulación, no expedientes reales. Para cada resultado abierto, registrar dueño y fecha de revisión. Ninguna receta sustituye análisis jurídico.

| # | Síntoma | Revisar | Evidencia / retest |
|---:|---|---|---|
| 1 | política dice nueva ley vigente 2026 | Ley 21.855 y versión BCN | L01 y matriz actualizada |
| 2 | proveedor dice no es OIV | resolución y actividad | fuente fechada, L22 |
| 3 | faltan categorías en inventario | fuentes, derivados, logs | DFD y L03 |
| 4 | uso nuevo de datos | finalidad e instrucciones | bloqueo L04 |
| 5 | base futura elegida hoy | versión y artículo | L05 |
| 6 | usuario revoca pero campaña sigue | lista supresión, cache | L06/L32 |
| 7 | API acepta columnas extra | lista permitida DTO | L07 |
| 8 | solicitud sin identidad | reloj y representación | L08–L10 |
| 9 | exportación contiene otro tenant | filtro sujeto/tenant y rol | L09/L15 |
| 10 | se cierra sin respuesta | workflow y evidencia | L10 |
| 11 | gestor borra contrato vigente | fundamento y hold | L11 |
| 12 | restaura y dato reaparece | ledger y derivados | L12 |
| 13 | RAG de salud sin EIPD | alto riesgo y alternativas | L13 |
| 14 | default comparte datos | configuración y enforcement | L14 |
| 15 | UUID se considera ACL | búsqueda por tenant y objeto | L15 |
| 16 | HMAC se anuncia anónimo | clave, enlace y auxiliares | L16 |
| 17 | OTP aparece en log | origen, proxy, APM | L17 y staging S14 |
| 18 | media de una persona | cardinalidad y diferencias | L18 |
| 19 | proveedor sin salida | contrato y migración | L19 |
| 20 | VPS local pero API extranjera | flujo, subencargados | L20 |
| 21 | se usa GDPR 72h en Chile | norma/fecha por ruta | L21/L24 |
| 22 | cliente esencial sin resolución OIV | alcance y calificación | L22 |
| 23 | CVSS define significancia | efecto art. 27 | L23 |
| 24 | reloj empieza al comité | hora de conocimiento | L24 |
| 25 | final contado desde detección | fecha de envío de alerta | L24 |
| 26 | se informa solo al cliente | rutas independientes | L25 |
| 27 | permiso genérico de auditoría | dueño, activo, acción | L26 |
| 28 | hash sin ancla | preservación, fuente y tiempo | L27 |
| 29 | versión PDF cambió | bytes y manifestación | L28 |
| 30 | magic link firma al abrir | GET, acto explícito y sesión | L29, staging |
| 31 | OTP reutilizable | consumo atómico y expiración | L29, staging |
| 32 | lote añade documento | manifiesto congelado y representación | L30 |
| 33 | autorización laboral al firmar | contrato/anexo previo | L31 |
| 34 | solo portal para copia final | remisión automática al personal | L31, staging |
| 35 | fiscalizador ve todo SaaS | tenant y mandato | L31, staging |
| 36 | FEA anunciada por TLS | definición y acreditación | expediente, R935 |
| 37 | reimporta correo retirado | supresión y conflicto | L32 |
| 38 | RAG revela cita de otra empresa | filtro antes del modelo | L33 |
| 39 | cache revive permiso antiguo | versión ACL e invalidación | L33, staging |
| 40 | gate verde sin evidencia | estado, prueba y dueño | L34 |
