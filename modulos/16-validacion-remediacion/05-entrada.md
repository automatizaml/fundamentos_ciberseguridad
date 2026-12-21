# 16.05 — Fronteras de entrada: bytes, Unicode, esquema y semántica

[Índice](README.md) · [Laboratorio D](laboratorios/D-entrada.md)

**Objetivo:** validar transformaciones antes de que los datos se conviertan en entidades de negocio.

Una entrada de red o archivo comienza como bytes. La codificación determina cómo se transforman en caracteres, el parser transforma caracteres a una estructura y el contrato de negocio valida sus propiedades. Un control aplicado en un nivel no reemplaza los demás. El laboratorio no escucha red, no lee archivos del usuario y utiliza bytes constantes de ejemplo.

La función carga limita a 1.024 bytes antes de decodificar UTF-8 estricto. JSON permite objetos, listas, cadenas, booleanos y números; el dominio solo requiere objeto con id, título y versión. Rechazamos claves duplicadas mediante object_pairs_hook para evitar interpretaciones divergentes entre componentes. Se niegan constantes no estándar y el tipo exacto int distingue True (en Python bool es subclase de int). La versión es entera de 1 a un millón. Un float 1.0 no es lo mismo para el esquema. No se aceptan atributos extra como tenant: el tenant procede del contexto de identidad, no del documento recibido.

## Unicode

Una secuencia formada por e más acento combinante puede ser canónicamente equivalente a é precompuesta. NFC normaliza para obtener una representación estable del título. El algoritmo excluye categorías Unicode C (incluidos controles, caracteres de formato y sustitutos) y márgenes de espacios; esto es una elección conservadora de aula que podría excluir escrituras o usos legítimos. No extrapolarla como política universal de nombres humanos. Un id usa un alfabeto ASCII explícito y longitud máxima de 16. Los títulos no son identificadores ni nombres de archivos.

La cantidad de caracteres no equivale al tamaño de su codificación UTF-8 ni a los grafemas que un usuario percibe. El límite de bytes original protege el coste de parseo; los límites de caracteres y tamaño normalizado acotan el dato de negocio. No permitir que el parser deba procesar un flujo ilimitado para descubrir posteriormente que el dominio permite solo 80 caracteres.

| Entrada | Razón de aceptación/rechazo |
|---|---|
| versión 1 | tipo y rango válidos |
| versión true | booleano, no entero exacto |
| versión 1.0 | flotante, no tipo admitido |
| id minúscula | alfabeto incompatible |
| título de 81 caracteres | longitud |
| título descompuesto canónico | NFC y conservación semántica |

Validar no es escapar. Si el título se muestra algún día como HTML, la salida debe codificarse según contexto. Si se guarda en SQL, se enlaza como parámetro; la validación no sustituye ninguna de esas medidas. Tampoco es autorización: un identificador correcto puede ser ajeno al actor.

**Práctica:** ejecuta los casos de límite 80/81, un duplicado de clave y UTF-8 inválido. Justifica la fase en la que se rechaza cada uno. Observa que la API de funciones del portal usa un subconjunto de estos controles; el parser completo es una práctica separada y no un endpoint integrado.

Referencias: R258, R259, R261.
