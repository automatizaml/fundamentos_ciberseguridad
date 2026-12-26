# 24 · Registro de riesgos, aceptación formal y trazabilidad de decisiones

**Competencia:** administrar el riesgo durante su vida útil, sin confundir actualización con borrado y sin aprobar por cálculo.

El registro es la memoria del proceso. Cada riesgo tiene ID estable, versión, escenario, período, activos, evaluaciones, supuestos, evidencia, dueño, tratamientos, decisión y revisión. El dato mutable «estado» debe tener historial: qué cambió, cuándo, quién y por qué. Un riesgo no se elimina cuando empeora un tablero.

## Estados y controles de transición

~~~mermaid
stateDiagram-v2
 [*] --> Identificado
 Identificado --> Evaluado
 Evaluado --> Tratamiento
 Tratamiento --> Verificado
 Verificado --> Aceptado
 Verificado --> Tratamiento
 Aceptado --> Revisar: cambio o expiración
 Revisar --> Evaluado
 Evaluado --> Retirado: no aplica justificado
~~~

Los estados de aula son una convención, no flujo normativo. Se permite retener con evaluación documentada aunque no exista un control nuevo; se requiere autoridad, límites, vigencia, razones, evidencia mínima y revisión. El caso de separación crítica no permite aprobación por una persona sin competencia ni sin prueba. Si falta evidencia, estado UNKNOWN/HOLD explícito. No se marca tratado hasta comprobar operación y recalcular residual. Un control aceptado puede deteriorarse.

## Ejemplo de aceptación

Escenario R-08: demora de cola por proveedor de correo, con mecanismo alternativo probado solo en entorno aislado. Dueño del proceso propone retención temporal hasta migración; define límite de 30 días, monitoreo de mensajes pendientes, alerta al superar umbral, autorización de responsable competente, excepción revocable y disparadores. Si en el caso de aula el plazo vence o control esencial queda UNKNOWN, no se renueva automáticamente. Si hay obligación no flexible, el documento de riesgo no la anula.

## Persistencia y concurrencia

Dos personas podrían editar una evaluación simultáneamente. Con control optimista de versión, UPDATE se condiciona a ID y versión esperada; si no actualiza exactamente una fila, rechaza y revisa. La escritura del nuevo estado y evento de historial debe ser atómica. Firmas, autenticación y separación reales no se implementan en el modelo. Hash por sí solo no prueba autoría, evita solo ciertas alteraciones si se dispone de ancla de confianza.

**Práctica:** [aceptación](laboratorios/L19-aceptacion.md), [ledger](laboratorios/L20-ledger.md). Rechaza vencimiento igual a fecha actual, actor no autorizado, conflicto de versión y transición ilegítima. Exporta expediente sintético y conserva justificación. Usa [registro](plantillas/04-riesgos.csv) y [decisión](plantillas/07-aceptacion.csv).
