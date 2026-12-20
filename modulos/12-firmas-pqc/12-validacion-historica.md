# 12. Validación histórica, revocación, evidencia y conservación a largo plazo

**Objetivo:** distinguir tiempo actual, tiempo de firma afirmado, tiempo con prueba de existencia y política de validación. Aplicar decisiones válida/inválida/indeterminada de manera explícita. ETSI EN 319 102-1 V1.4.1 y RFC 4998 (R178/R179).

## 1. Una verificación hoy sobre una firma de ayer

Supón certificado válido 1 enero–31 diciembre, firmado supuestamente 15 marzo, sello TSA del 16 marzo y consulta actual 1 febrero del año siguiente. Una comprobación de certificado al instante actual devuelve vencido. No implica que firma naciera inválida. Para evaluación histórica se requieren prueba temporal pertinente, certificado y ruta aceptados bajo política relevante, revocación aplicable, algoritmo permitido y evidencia que permita reconstruir el juicio. Si el timestamp no existe, signingTime no logra por sí solo fijar fecha independiente. Si hay token válido del 16 marzo, prueba existencia de objeto en esa fecha, pero la fecha más favorable del acto se deriva conforme política y evidencia; no inventar hora exacta.
CRL/OCSP históricas: verificar firma/ámbito y vigencia de evidencia; retener tiempos thisUpdate/nextUpdate, revocationTime e invalidityDate (si procede) y razón. Revocado el 20 abril no prueba necesariamente que clave fue segura hasta ese día: investigación puede indicar compromiso previo. Una respuesta actual good no prueba que todo era correcto en escenario histórico. Una CA puede haber cambiado cadena o retirado raíz; se debe preservar política y estado de confianza en el momento pertinente, no importar cualquier certificado embebido. Si evidencia insuficiente, no convertir indeterminado a válido.

## 2. Algoritmos y niveles de resultado

Normas ETSI distinguen estados de validación (p. ej., TOTAL-PASSED, TOTAL-FAILED, INDETERMINATE) con subindicaciones y procesos. El modelo validacion.py usa resultados en español de política didáctica diferente: "válida según perfil", "inválida", "indeterminada". Sus entradas booleanas representan resultados previos ya evaluados; no verifica directamente cripto ni token. No es implementación ETSI, decisión legal o certificación. Sirve para evitar lógica binaria engañosa. Rechaza integridad, firma, cobertura o autorización fallida; ausencia de tiempo confiable, revocación conocida, ruta aceptada o algoritmo permitido produce indeterminado; fechas de referencia fuera de ventana o revocación anterior/proporcional a la referencia según modelo producen inválida. Revocación posterior a referencia permite continuar solo en hipótesis simplificada sin compromiso previo ni política restrictiva. El caso real es más complejo.

| Condición observada | Interpretación técnica |
|---|---|
| Digest no coincide o firma falla | Evidencia alterada o no válida |
| Cobertura incompleta para revisión requerida | No aceptar el documento mostrado |
| Raíz de confianza ausente | No se puede acreditar identidad según política |
| Certificado vencido ahora, prueba sólida de fecha dentro de validez | Evaluar histórico con evidencia aplicable |
| Timestamp verificable, revocación relevante desconocida | Indeterminado, requiere evidencia/política |
| Algoritmo históricamente robusto ahora inseguro, protección previa | Evaluar prueba de existencia anterior a deterioro |
| Firma íntegra pero actor sin rol | No autoriza acto de negocio |

No usar un booleano de librería como estado de documento «firmado» final. El registro debe indicar revisión, política versionada, referencias de cert/raíz, evidencia de fecha, estado, algoritmo, motivo, límites y validación app. Evitar mostrar «firma inválida» para una firma no verificada por razones de confianza como si se hubiese probado una alteración. Ambos no aprobados para operación de alto riesgo, pero las causas y remediaciones son diferentes.

## 3. Preservar bytes y evidencia

Guardar original exacto y revisiones (o conjunto que permita reconstrucción inequívoca), CMS/tokens/certificados, estados de revocación aplicables, política/trust list histórica, bitácora de eventos y decisiones, prueba de consentimiento y entrega, huellas y formato. Un paquete de evidencia no es backup por sí solo. El backup sirve para restauración operacional; conservación busca reproducibilidad y autenticidad verificable con acceso independiente y plazo definido. Un respaldo de base de datos sin bytes de documentos o con objetos sobrescritos no recupera acto firmado. 
RFC 4998 Evidence Record Syntax (ERS) describe estructuras para evidencia de existencia e integridad durante periodos largos; emplea archive timestamps y, según diseño, árboles de hash para varios datos y renovación de evidencia. No confundir ERS con esquema Merkle simplificado del módulo. Antes de que un algoritmo de hash deje de proporcionar seguridad suficiente, se puede necesitar renovación con nuevo hash sobre datos originales y evidencias previas; un nuevo sello sobre un digest antiguo débil por sí solo no repara riesgo de colisión. Si algoritmo de firma se depreca, se preserva evidencia de existencia de firma antes del momento de riesgo con técnica y política adecuada. No sustituir firma antigua por una nueva y declarar que fue hecha en fecha antigua. 
Práctica archive.py firma un manifiesto de nombres permitidos, longitud y digest; se valida contra pública del servicio confiable. No almacena paquete persistente ni prueba TSA/LTV completa. Puede detectar archivo faltante, modificación y agregado no previsto, pero no acredita que contenido de cada pieza (p.ej. informe) sea verdad. Si clave de sello comprometida, requiere checkpoint externo, evidencia temporal y política de incidente. 
Diseño de conservación: almacenamiento de objetos versionado y/o retención WORM bajo políticas legales, control de acceso y segregación, verificación periódica, backups cifrados separados con prueba restauración, formato exportable y lectura independiente. No prometer inmutabilidad absoluta con hash local; administrador que puede reemplazar contenido, manifiesto y clave puede fabricar estado alternativo. Evitar permanencia indebida de datos personales: retención depende de obligación legal, propósito y necesidades probatorias, considerar suspensión de borrado por litigio conforme a política; no elegir «para siempre» para todo.

**Práctica:** [N](laboratorios/N-validacion.md), [P](laboratorios/P-archivo.md). Toma seis escenarios y explica qué evidencia adicional cambiaría resultado sin alterar verificador. Revisa qué se preserva si una autoridad deja de operar.
Siguiente: [marco chileno](13-chile.md).
