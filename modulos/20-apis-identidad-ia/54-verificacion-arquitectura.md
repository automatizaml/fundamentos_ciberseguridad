# 20.54 — Plan de estudio aplicado, controles de aceptación y casos de regresión

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L33-integrador.md) · [Código](codigo/integrador.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### De aprendizaje a trabajo semanal

Secuencia sugerida: bloque 1 identidad/factores (01–11); bloque 2 OAuth/OIDC/JOSE (12–24, 44–45); bloque 3 autorización/transacciones (25–32, 49–51); bloque 4 IA/agentes (33–40, 46–47); bloque 5 operacional/integrador (41–43, 48, 52–54). No es receta de instalación; estudiar cada capa, ejecutar laboratorio y escribir hipótesis/oráculo. Una persona que sabe programar Python/SQL debería poder explicar por qué cambia estado y cómo se verifica, no sólo usar biblioteca. Para cada sesión de estudio predice salida, ejecuta, modifica un dato sintético, añade un negativo y registra limitación.

### Taller de aceptación para los dos proyectos

Firmatraza: inventario de tipos de usuario, firmas y destinatarios; definir scope por API, matriz por estado de documento; usar IdP y sesión/perfil de firma; corregir acceso a documentos, datos de tenant y archivos; diseñar link acotado y revocable; comprobar doble acto, versión, baja y auditoría. Deepquery: inventario de corpus y conectores, clasificación y ACL en índice; credencial de servicio acotada y subject; autorización previa a ranking y citas; cache versionada, tool schema, política de efectos, aprobación y presupuesto; pruebas con documentos artificiales de dos tenants. En ambos: rotación, recuperación, PII, observabilidad, RLS y restauración comprobadas. No tocar servicios reales por este módulo ni asumir que la arquitectura actual tiene defectos: son objetivos de verificación.

### Evidencia de aceptación

Una prueba define entrada, ambiente, versión, acción, expected status, expected state, datos que NO deben cruzar frontera, resultado observado, referencia a salida redactada, responsable y retest. Si sólo simula, tipo MODELO; si ejecuta biblioteca, CRIPTO_LOCAL; si ASGI, FRAMEWORK_MEMORIA; si motor DB memoria/temporal, MOTOR_LOCAL; si staging real, STAGING con parámetros y autorización. No declarar un nivel de cumplimiento a partir de porcentaje agregado. Para control obligatorio pendiente, mantener gate pendiente.

Para asegurar profundidad pedagógica, el módulo añade ejercicios de cálculo (entropía/ventanas/KDF/TTL), tablas de decisión, escenarios de concurrencia, diagramas, pruebas y casos de negocio aplicados. Las preguntas distinguen autenticación, autorización, integridad, efecto y evidencia. Usar fuentes primarias y revisar perfil/versión de tecnología. No convertir las políticas ilustrativas de expiración en recomendación universal.

**Pregunta final:** si un empleado baja en A y el chatbot sigue contestando usando cache, ¿qué capas revisar? Identidad/versión, sesiones, tokens, ACL/corpus, key de cache e invalidación, workers en vuelo, autorización de salida, auditoría y SLA. El problema es composición de controles, no etiqueta JWT.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L33-integrador.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R380, R417, R434 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
