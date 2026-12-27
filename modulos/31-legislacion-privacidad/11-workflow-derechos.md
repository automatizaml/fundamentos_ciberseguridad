# 11 · Construir un workflow de atención de derechos y exportación protegida

**Objetivo:** convertir un derecho de acceso o rectificación en proceso verificable que no genere una nueva fuga.

1. Recibir por canal anunciado, asignar ID, fecha y dueño. No solicitar datos innecesarios.
2. Verificar identidad o representación con intensidad proporcional; no enviar todo por correo no verificado.
3. Delimitar servicio, tenant, actividad, período y derecho; registrar qué parte corresponde al responsable o encargado.
4. Buscar en inventario (sistema primario, objetos, exportaciones, derivados), no en bases ajenas.
5. Evaluar restricciones, titularidad compartida y causales; decidir con autoridad competente.
6. Preparar respuesta minimizada, protegida, formato y canal aceptables; revisar por segundo rol en casos complejos.
7. Entregar y registrar fecha, contenido/huella y remisión protegida; aplicar cambios derivados.
8. Cerrar con evidencia y revisión; escalar vencimiento y tutela aplicable.

Un sistema multiempresa puede tener sujeto con correo idéntico en dos tenants. Consultar solo por correo sin tenant es error de autorización. Si solicitante representa a otra persona, no basta conocer RUT. Un exportador puede incluir objetos de terceros contenidos en expedientes: la autorización de acceso a una tabla no concede automáticamente derecho sobre todos los campos/adjuntos. Usa vista específica por derecho, política de redacción, limitación por tenant y relación con titular, y revisión humana. Una descarga debe ser de vida limitada conforme diseño y no revelar URL en logs.

## Diseño de estados

~~~mermaid
stateDiagram-v2
 [*] --> RECEPCION
 RECEPCION --> VERIFICACION
 VERIFICACION --> ANALISIS
 ANALISIS --> PREPARACION
 PREPARACION --> REVISION
 REVISION --> RESPUESTA
 RESPUESTA --> CIERRE
 VERIFICACION --> PENDIENTE
 PENDIENTE --> VERIFICACION
 REVISION --> ANALISIS
~~~

Un bloqueo de identidad no borra el reloj legal, ni pausa automáticamente un plazo; registra pendiente y escala jurídicamente. Una respuesta negativa debe tener fundamento y mecanismos correspondientes según versión. Los canales y plazos internos deben estar por debajo de límites aplicables para incorporar revisión, no esperar hasta último día.

**Práctica:** [L09](laboratorios/L09-exportacion.md) ejecuta consulta SQLite local por tenant y sujeto con campos autorizados, rechaza falta de identidad y muestra mismo identificador en dos tenants. [L10](laboratorios/L10-workflow.md) comprueba estados, dueño y cierre con evidencia. Utiliza [plantilla](plantillas/05-solicitudes-derechos.csv). No implementar un portal de derechos real sin validación de identidad, canal y reglas.
