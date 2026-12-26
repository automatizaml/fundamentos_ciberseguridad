# 40 · Diseño de controles, objetivos, familias y pruebas de efectividad

**Competencia:** derivar controles de escenarios y requisitos, describir mecanismos y verificar desempeño.

ISO/IEC 27002:2022 ofrece orientación de controles; su organización temática distingue áreas organizacionales, humanas, físicas y tecnológicas. No basta elegir una familia. Cada control debe tener propietario, objetivo, población, frecuencia, diseño, operación, criterio, evidencia, límites y procedimiento de fallo. Usa el módulo 29 como método de evaluación.

## Ejemplos de diseño por familia (IDs propios)

| Área | Control local | Mecanismo | Riesgo mitigado | Prueba de operación |
|---|---|---|---|---|
| organizacional | revisión y aprobación cambio | segregación y criterios | error de configuración | muestreo y verificación de aprobación |
| personas | baja/cambio de roles | evento RRHH, revocar acceso | permiso obsoleto | casos sintéticos alta/baja |
| física | custodia y acceso físico | zonas y responsables | pérdida de equipo | registros y revisión de proveedor |
| tecnológica | autorización por objeto | tenant+rol+acción con denegación por defecto | exposición | caso positivo/negativo |
| tecnológica | recuperación consistente | backup, prueba y reconciliación | pérdida/integridad | restore integral |
| organizacional/tecnológica | respuesta | proceso y señal | tiempo de exposición | tabletop y simulación |

Un control preventivo no es garantía de ausencia de incidente; un correctivo no evita evento. Un control detectivo puede acortar tiempo de respuesta, pero necesita cobertura y equipo que actúe. En diseños multicapa, verifica causa común y conducta con fallo. 

## Contrato de control

«Para toda solicitud de lectura de documento, se verifica identidad autorizada, tenant del actor y tenant del objeto antes de responder; se deniega por defecto cuando falta permiso o contexto. Responsable: dueño de app; evidencia: pruebas de reglas y revisión de cambios; universo: rutas lectura/exportación y procesos asíncronos». El contrato debe incluir qué queda fuera (por ejemplo, acceso directo administrativo DB) y controles separados. El caso de prueba negativo «actor A intenta leer objeto B» de fixture no debe ejecutarse sobre terceros.

## Evaluación y actualización

Distingue diseño (si implementado como previsto permitiría objetivo), implementación (existe en el entorno) y operación sostenida. Códigos de configuración prueban intención; una prueba exacta prueba un caso; muestra de ejecuciones permite inferencia limitada. Cuando falla un control, evalúa consecuencia para escenarios, retest y vigencia. No conviertas «90% controles implementados» en seguridad 90%.

**Práctica:** redacta contratos para acceso por tenant, restore, proveedor correo y baja de permisos. Vincula a riesgos y [SoA](39-declaracion-aplicabilidad.md), liga evidencia con versión. Lectura [ISO/IEC 27002](referencia/fuentes.md#r912), [módulo 29](../29-auditoria-controles/README.md).
