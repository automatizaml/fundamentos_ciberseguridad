# 18.04 — LIKE, patrones, Unicode, tipos y semántica de búsqueda

[Índice](README.md) · [Laboratorio D](laboratorios/D-busqueda.md) · [Código](codigo/busqueda.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio D.

Un parámetro resuelve la ambigüedad sintáctica, no siempre la ambigüedad de negocio. En LIKE, % representa cualquier secuencia y _ un carácter. Un usuario que busca literalmente “100%” no necesariamente quiere todos los títulos que comiencen con 100. El patrón del laboratorio elige ! como carácter de escape y escapa primero el propio !, después % y _. Luego añade comodines de la función, no del usuario. Especifica ESCAPE en la sentencia, enlaza el resultado. Probar patrones de tamaño limitado y su significado. PostgreSQL admite LIKE e ILIKE; la sensibilidad a mayúsculas y comparación dependen de colación y operador, por lo que no se debe copiar la salida SQLite como evidencia de PostgreSQL.

Los tipos son parte del contrato: fecha con zona horaria, decimal con escala, intervalo, booleano, identificador, JSON. Evitar truncar números o admitir NaN donde no tiene sentido. Distinguir cadena vacía, ausencia y nulo. Un nombre válido puede contener caracteres Unicode combinados; para búsquedas puede considerarse normalización canónica según finalidad, pero no normalizar arbitrariamente documentos firmados o digests: cambia bytes y puede invalidar evidencia criptográfica. Para claves de identidad, elegir reglas explícitas de equivalencia y unicidad. PostgreSQL usa tipos y colaciones; no confiar en la representación de pantalla.

En un servicio que permite expresiones regulares de clientes, incluso sin inyección SQL, la complejidad computacional puede causar consumo desproporcionado. Define una gramática de búsqueda limitada, tamaño de consulta, timeouts, máximo de resultados y observación de latencia. En gráficos de RRHH, no confundir un filtro vacío con una selección de todas las empresas. Para números de contrato, compara el valor exacto, no LIKE salvo requisito.

El código observa % y _ como literales en dos títulos de aula. El título Plan_2026 no debe coincidir con el carácter % literal. El patrón "Plan" coincide con dos filas de A y ninguna de B. Caso de prueba adicional: carácter de escape literal !. No hay SQL libre ni datos de clientes.

**Preguntas:** ¿por qué escapar LIKE no es lo mismo que escapar SQL? ¿Debes almacenar una cadena normalizada o el original si el documento está firmado? ¿Qué límite aplicarías a una búsqueda de texto en Firmatraza?

## Referencias

R296, R297, R299; consultar [fuentes primarias y versiones](../../docs/referencias.md).
