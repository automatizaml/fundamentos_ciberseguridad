# 15.03 — Anatomía de vulnerabilidades de lógica y aplicaciones multitenant

[Volver al módulo](README.md) · [Laboratorio B](laboratorios/B-autorizacion.md)

**Objetivos.** Separar autenticación, autorización, validación y aislamiento; formular una matriz de decisiones y evitar confundir controles de capas distintas.

Un login/TLS demuestra aspectos de identidad y protección del canal, no que el usuario pueda leer cualquier recurso. La autorización depende de sujeto, recurso, acción, contexto y estado de política. Para aplicaciones documentales, un usuario del tenant T1 puede tener permiso de lectura sobre su documento D1 y no sobre D2 del mismo tenant; tampoco puede acceder a D3 de T2 aunque ambos tengan propietario con el mismo identificador lógico.

Define una decisión booleana `P(s,r,a,c)`. La política de nuestro fixture solo implementa lectura: el sujeto debe tener usuario y tenant no vacíos, el tenant del recurso debe coincidir, y luego su rol debe permitir lectura del equipo o lectura propia con coincidencia de propietario. No hay rol superadmin ni excepciones, ambos requerirían policy separada. Es una regla defensiva, no aplicación web desplegada.

| Contexto | Recurso | Resultado esperado |
|---|---|---|
| U1/T1, lector propio | D1/T1/U1 | Permite |
| U1/T1, lector propio | D2/T1/U2 | Deniega |
| U1/T1, lector propio | D3/T2/U1 | Deniega |
| U1/T1, lector equipo | D2/T1/U2 | Permite |
| U1/T1, lector equipo | D3/T2/U1 | Deniega |
| Usuario sin rol | D1/T1/U1 | Deniega |

Lo relevante es probar la decisión de cada caso de autorización en memoria. Si se sustituyera la identidad lógica de tenant por un texto recibido sin verificar, el invariante podría no representar identidad confiable. En producción, el contexto debe resultar de verificación de sesión/token, resolución de pertenencia y control central de acciones. Un rol sin contexto de pertenencia no otorga acceso cruzado.

## Separar código, datos y contexto

Las vulnerabilidades de inyección se originan al mezclar datos y lenguaje de control en una frontera de interpretación. En SQL, valores parametrizados deben viajar por el mecanismo de parámetros del driver; los identificadores dinámicos requieren alternativas predefinidas o mecanismos específicos de composición segura. En HTML, reglas de codificación dependen del contexto de salida; escapar para un atributo difiere de escapar para un fragmento de texto. En ejecución de procesos, lo preferible es no invocar shell; las APIs de argumentos estructurados ayudan a separar datos, pero el programa invocado también tiene semántica propia y necesita límites. La lección no utiliza cadenas maliciosas, entornos vulnerables ni evalúa sistemas fuera de fixture.

En una API de documentos, riesgos adicionales incluyen permisos de descarga, caché con clave incompleta, subida de archivos sin límites, inconsistencias de validación entre API e ingestión asíncrona y lógica de tokens de firma. La BD con RLS puede constituir una barrera adicional, pero su efecto depende del rol efectivo y de políticas reales. Una cuenta propietaria puede tener tratamiento especial; un rol privilegiado puede no quedar sujeto a las mismas políticas. No confiar en una capa simplemente por haberla declarado. Pruebas de aplicación y de datos son complementarias.

## Causa e impacto

Una debilidad de autorización puede degradar confidencialidad, integridad, disponibilidad o una combinación, según las operaciones afectadas. No puntuar impacto alto automáticamente por leer el nombre de una clase CWE. Considerar qué datos o acciones quedan expuestos y qué propiedad de negocio se pierde. Si se desconoce alcance, consignar la limitación.

Corregir implica centralizar la decisión, verificar contexto y hacer que todas las rutas reutilicen las mismas invariantes. Retest requiere comprobar permisos positivos y negativos; no basta que el acceso denegado funcione si la corrección bloqueó funcionalidades legítimas. Una prueba de documento propio valida ausencia de regresión de autorización, no vulnerabilidades ajenas.

En [autorizacion.py](codigo/autorizacion.py), revisa cómo `and` se aplica a tenant antes de cualquier rol; las pruebas verifican defecto de contexto, usuario vacío, dueño distinto y rol de equipo. No se utilizan tokens verdaderos ni consultas de BD. Enlaza este laboratorio con el módulo 13 y con futuras verificaciones de aplicación.

Referencias R229, R232 y R246.
