# 15 · Privacidad desde el diseño y por defecto

Diseño significa decidir antes de construir; por defecto significa que una persona no necesite configurar quince opciones para evitar usos innecesarios. En la reforma futura el art. 14 quáter formula deber específico. Aplicarlo hoy es una inversión preventiva, no una declaración de cumplimiento.

## Arquitectura del portal documental

```mermaid
flowchart LR
  U[Usuario] --> P[API: autorización y propósito]
  P --> M[Datos mínimos]
  P --> E[Eventos sin contenido]
  M --> V[Bóveda de documentos]
  V --> B[Backups restringidos]
  P --> X[Exportación autorizada]
```

Un registro de RRHH debería iniciar con perfil de acceso mínimo; analítica agregada, notificaciones y compartición externa deshabilitadas salvo necesidad explícita. El mismo criterio se aplica al alta de un tenant, cambios de contrato y versiones nuevas. Un parámetro de privacidad no protege nada si la API no lo hace cumplir.

Ejemplo: un estado de firma visible para el empleador no requiere mostrar el RUT completo, correo personal, OTP ni dirección IP al resto de empleados. Un endpoint de lista devuelve un DTO de estado; un segundo endpoint con rol específico obtiene documento. La API valida identidad, tenant, objeto y finalidad antes de consultar. Asegurar también tareas de fondo, cache y exportaciones.

En diseño de interfaces, distinguir: aceptar términos comerciales, autorización laboral previa cuando proceda, información sobre tratamiento y manifestación específica de firma. Evitar casillas preseleccionadas para lo opcional. No esconder el retiro. Revisar a cada versión si se añaden telemetría, SDK o integraciones con acceso a datos.

[L14](laboratorios/L14-privacidad-defecto.md) verifica configuración restrictiva y muestra que una opción desconocida bloquea aprobación. Fuente [R929](referencia/fuentes.md#r929).
