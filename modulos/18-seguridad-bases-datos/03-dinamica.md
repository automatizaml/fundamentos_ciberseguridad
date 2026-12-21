# 18.03 — SQL dinámico controlado, orden, filtros e identificadores

[Índice](README.md) · [Laboratorio C](laboratorios/C-dinamica.md) · [Código](codigo/dinamica.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio C.

## Separar tres clases de entradas

Un valor se enlaza: número, fecha, texto, UUID. Un identificador como tabla o columna forma parte de la gramática; no puede sustituirse con un parámetro de datos. Un operador o palabra clave (orden ascendente o descendente) tampoco es un valor. Interpolarlos a partir de texto libre es incompatible con el control del programa.

El patrón de aula convierte una opción de negocio en un fragmento fijo: id, titulo o version. La dirección usa otro diccionario de dos opciones. Sólo estos fragmentos elegidos por el programa se concatenan; tenant y límite son argumentos. Un identificador bien citado puede no tener permiso de acceso: por ello una allowlist de campos es más fuerte que citar todo lo que llegue. Las utilidades de composición del driver, como Identifier de psycopg, permiten citar nombres legítimos cuando existe una necesidad real; deben operar *después* de decidir si ese nombre está autorizado. Para un SaaS, es mejor ofrecer nombres externos de filtros y mapearlos a columnas internas conocidas.

Ejemplo de endpoint: lista de documentos, ordenado por fecha o versión. Validar antes de abrir transacción. La paginación necesita orden estable; para fechas repetidas, añadir desempate por PK dentro de un tenant. OFFSET grande sigue siendo costoso y puede producir omisiones/duplicados ante cambios concurrentes; keyset pagination utiliza un cursor de posición validado (no SQL libre) y condición fija que combina los valores de orden. El cursor no debe ser una autorización: revalidar actor y tenant.

Para filtros opcionales, formar una lista de predicados fijos, no una expresión del usuario. Si no hay filtro, el requisito de tenant sigue siendo obligatorio. Las listas deben tener cardinalidad acotada; en psycopg, una lista adaptada como array combinada con ANY es una posibilidad cuando el diseño de tipos y semántica de vacío están definidos. No construir una cadena de ids; comprobar límites y tipos. Si una lista es vacía, decidir de antemano si corresponde a cero resultados, no quitar accidentalmente el filtro.

## Casos de prueba

El orden descendente por versión entrega id 3 y luego 1 en A; empate se resuelve por id. El límite es entero estricto y acotado: true de JSON puede mapear a bool de Python, y bool es subclase de int. Por ello type(x) is int es una comprobación deliberada. Prueba orden no reconocido, dirección no reconocida y límites fuera de rango. El usuario no elige tabla, schema ni función. Si necesitas consultas analíticas de usuario, crea una interfaz estructurada de métricas y dimensiones, no un cuadro de SQL con credenciales de la aplicación.

**Invariante:** para cada combinación admitida, tenant permanece enlazado; al rechazar opciones, no ejecutar SQL y no devolver texto interno de la consulta.

## Referencias

R296, R297, R298; consultar [fuentes primarias y versiones](../../docs/referencias.md).
