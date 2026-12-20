# 14. Verificación de aislamiento y efectos en base de datos

## Objetivos

Evaluar una invariante de aislamiento multitenant con SQLite en memoria, comprobar una operación permitida y una denegada, demostrar por qué una respuesta no basta cuando hay persistencia. Prerrequisito: lección 08 y módulo 12 (flujo documental).

## 1. Identidad y clave de recurso

En un SaaS con varias empresas, dos tenants pueden tener el mismo identificador local de documento. Si un sistema interpreta el ID local como global, puede mezclar recursos. El diseño de un esquema puede usar clave primaria compuesta (tenant,id) para afirmar unicidad por tenant y una política de autorización ligada a pertenencia. La clave compuesta no implementa por sí misma autorización de acceso: la decisión debe ligarse a identidad confiable en cada operación y verificarse en backend. PostgreSQL RLS puede añadir una defensa propia, pero depende de roles, bypass, políticas y contexto de sesión; no se usa ni se certifica aquí.

En [base_datos.py](codigo/base_datos.py) se crea SQLite real en memoria con tres filas ficticias: LAB-A D1, LAB-B D1 y LAB-B D2. Se compara antes y después la vista ordenada por tenant,id. El script representa una función de edición aprobada con parámetro tenant de fixture. No recibe entradas del usuario ni conexión externa. En aplicación real este parámetro provendría de una decisión de acceso y sesión validadas; no se debe confiar en la afirmación de un cliente.

## 2. Operación permitida: control positivo

El SQL parametrizado de la función:

```sql
UPDATE expediente
SET texto = ?
WHERE tenant = ? AND id = ?;
```

Los valores son parámetros; no se concatenan cadenas SQL. La cláusula delimita por tenant y recurso. El programa ejecuta modificación de LAB-A D1 con un texto ficticio y verifica rowcount=1. Luego compara las filas de LAB-B sin cambio. El criterio tiene dos partes: el objeto esperado cambió y los objetos vecinos no. La comprobación de rowcount sola sería insuficiente: podría cambiar exactamente una fila equivocada. La comparación antes/después de una vista ordenada y pequeña es un oráculo adicional.

La conexión de SQLite usa un contexto de transacción para la operación; el cierre se hace explícitamente. Si el bloque termina sin excepción, la operación se confirma; en caso de excepción se revierte por el manejador de contexto. En un sistema real se debe considerar aislamiento, transacciones concurrentes, triggers, colas, caché y eventos. El fixture no demuestra eficacia de todas las escrituras ni permisos SQL reales.

## 3. Operación sin pertenencia: control negativo

Se solicita lógicamente LAB-A D2, que no existe para A pero existe en LAB-B. La función parametrizada actualiza cero filas; una capa de servicio hipotética de aula representa ese resultado como 403. No se hace una petición HTTP ni se intentan obtener datos de B. Se compara la vista completa con snapshot inmediatamente posterior al control positivo. Se espera igualdad exacta. No inferir que el código de producción debería siempre devolver 403: una política puede decidir 404 para ciertos casos, lo que se documenta en un oráculo diferente.

- Precondiciones: fixtures y pertenencias correctos, no hay otros escritores.
- Control positivo: modificación propia válida, una fila, otros tenants intactos.
- Control negativo: modificación cruzada no autorizada de fixture, cero filas, todas intactas.
- Evidencia: estados, contadores y booleans; no se exportan contenidos.
- Limpieza: cierre de conexión y eliminación de la base en memoria, sin garantía de ceroization.

La salida comprobada es ('pasa','pasa',True,True). Los tests verifican también clave compuesta y estado cruzado. Se usan únicamente datos sintéticos. La función editar no implementa política de identidad real; un actor que puede llamar la función arbitrariamente podría proporcionar otro tenant. El fixture modela el contexto confiable de la prueba; para producción se necesita autenticación, autorización por recurso, rol de base de datos, separación de responsabilidades, registro y controles de aislamiento en todos los caminos.

## 4. Caso de carrera y efectos

Una aplicación podría usar patrón comprobar pertenencia y luego editar en una transacción independiente. Entre ambas acciones, un cambio de pertenencia podría invalidar la decisión. Es TOCTOU. Diseñar una operación atómica, verificar estado/versión/tenant en el WHERE o bajo bloqueo apropiado y comprobar rowcount. El test de una operación secuencial no reproduce carreras; no se debe declarar seguridad frente a concurrencia. El módulo 12 posee un modelo de idempotencia, y el módulo 20 profundizará en autorización de APIs. Para evaluación real, los casos concurrentes requieren fixture controlado y coordinación.

Además, un 403 puede ocultar un efecto secundario (registro de negocio, notificación, fila parcial). El caso negativo no debe imponer ausencia de todo cambio si la auditoría exige evento de denegación; debe definir efectos permitidos (registro mínimo) y prohibidos (cambio de expediente, envío de correo, extracción de datos). Se verifican por separado, no se suman ciegamente.

## 5. Cobertura contextual

La prueba demuestra dos comportamientos para una función y tres filas, no aislamiento integral. Otros caminos: búsqueda, exportación, archivos, colas, RAG, renderizado, tareas en background, backup y restauración, agregados/reportes. Diseñar casos de esas dimensiones en futuras unidades según alcance. Los mecanismos de protección de datos de IA deben vincularse a tenant y permisos antes de recuperación y generación; el curso no hace evaluación de sistemas reales. Identificar qué controles no fueron examinados.

**Práctica:** [Laboratorio L](laboratorios/L-bd.md). Asegura que D2 existe en LAB-B antes de probar el caso negativo y que no cambia. Explica cómo un reporte con solo código 403 sería insuficiente. [Siguiente](15-priorizacion.md).
