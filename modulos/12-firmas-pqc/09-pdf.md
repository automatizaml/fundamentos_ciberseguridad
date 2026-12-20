# 09. PDF firmado: revisión binaria, ByteRange, /Contents y validación estructural

**Objetivo:** generar un PDF real mínimo con firma CMS detached, entender exactamente qué bytes protege y por qué corroborar estructura y cobertura. ISO 32000-2 §12.8 y erratas PDF Association (R176); ETSI EN 319 142-1 (R177).

## 1. Anatomía de un PDF

PDF no es una imagen plana ni un texto. El archivo comienza con cabecera %PDF-, contiene objetos numerados, por ejemplo catálogo /Catalog, árbol /Pages y páginas /Page, recursos, streams con datos (pueden comprimirse), referencias indirectas, tablas o streams de referencias cruzadas y trailer/ubicación startxref. El lector resuelve objetos y revisiones. Una firma integrada se coloca en un campo de formulario de tipo /Sig cuyo valor referencia un diccionario de firma. Una representación visual, un nombre dibujado o un QR no son por sí mismos firma digital. Puede existir firma invisible, visible pero inválida, o informe visual no cubierto por la firma.

El archivo a firmar necesita incluir a su vez una firma cuyo tamaño/valor se conoce solo después del cálculo. La solución es reservar espacio en /Contents y definir intervalos /ByteRange. La entrada /ByteRange forma parte de bytes firmados, por lo que se escribe su valor definitivo antes del digest. El espacio reservado debe ser suficiente para CMS final, cadena y atributos; introducir una firma más larga que reserva obliga a generar de nuevo la revisión y calcular otra firma. No desplazar offsets después de firmar.

## 2. Qué son los cuatro números

En un caso de una sola firma PDF, /ByteRange [0 a b c] representa dos intervalos de bytes [0,a) y [b,b+c). El primer valor es offset 0, los demás offset/longitud alternados; b no es la longitud de gap. El digest se calcula sobre concatenación PDF[:a] || PDF[b:b+c]. La cobertura debe ir desde comienzo hasta final de revisión que añade firma, excluyendo solo valor de /Contents (incluyendo delimitadores del string en esta representación). No se trata de firmar «todo salvo cualquier pedazo que el atacante elija». El validador debe comprobar que gap corresponde exactamente a Contents esperado, sin huecos adicionales, límites de archivo y revisión, números enteros no negativos, no solapamiento y estructura coherente. Ejemplo ilustrativo si N=20.000, a=600, b=17.000, c=3.000: gap 16.400 bytes y contenido cubierto 3.600 bytes. El byte a es primero del gap, b es primero de fragmento siguiente.

```text
offset 0             a                 b                 N=b+c
| bytes firmados |< /Contents: valor CMS >| bytes firmados |
|<------ a ----->|<------ b-a ----------->|<----- c ------>|
SHA256 = H(PDF[0:a] || PDF[b:N])
```

Un hash del PDF final completo (incluyendo Contents) es útil para inventario y preservación, pero no es el hash de ByteRange que CMS protege. Una posterior modificación que no cambia los bytes de revisión firmada puede preservar hash de esa revisión mientras cambia significado del archivo final. Por ello verificar solo matemática/ByteRange no basta para aceptar documento final; ver lección 10.

## 3. Laboratorio: un PDF firmado de verdad

pdf_firma.py construye siete objetos: catálogo con AcroForm, páginas, página y fuente Helvetica, stream sintético, diccionario de firma, y anotación Widget de campo invisible. Calcula offsets reales y tabla xref clásica. Escribe /ByteRange con cuatro campos de ancho fijo de diez dígitos, /Contents <000...> reserva de 8192 bytes binarios representados como 16384 hex chars más delimitadores. En la fixture validada N=17364; a y b se obtienen en tiempo de ejecución. Los campos de ancho fijo permiten reemplazar números sin desplazar xref. El CMS se genera detached sobre la concatenación de rangos (Binary) y se coloca como hex seguido por relleno cero. El lector interpreta DER según longitud ASN.1 real; el validador de aula comprueba que los bytes sobrantes son cero en el perfil, no usa rstrip(0) que puede comerse bytes legítimos de firma/DER.

Se producen dos variantes: /SubFilter /adbe.pkcs7.detached (CMS genérico) y /ETSI.CAdES.detached con atributo ESS por OpenSSL -cades. Son PDF reales mínimos de aula que dos mecanismos verifican: script verifica perfil exacto, root y firmante y CMS mediante OpenSSL; opcionalmente Poppler pdfsig revisa matemáticamente la firma. En pdfsig se selecciona explícitamente comprobación criptográfica sin confianza externa (-nocert -no-ocsp), solo sobre PDF propia de aula; **no es validación de confianza ni recomendación para verificar documentos de terceros**. La raíz se mantiene separada y la comprobación de confianza la realiza el wrapper. El laboratorio no emite un certificado acreditado, no declara conformidad PAdES y no incluye actualización incremental ni niveles LT/LTA.

## 4. Verificar un PDF desconocido es mucho más complejo

La función check de aula exige coincidencia de todos bytes de plantilla fuera de Contents, un único gap fijo, DER válido acotado, cero padding, CMS con una sola hoja esperada, no permite bytes posteriores. Esto es política de fixture, no parser PDF genérico. No se aplica a documentos externos: otros PDF válidos tienen streams, xref streams, linearización, cifrado, revisiones, tamaños y campos distintos. En un producto utiliza validador PDF mantenido que interprete estructura completa y revisiones, y motor de validación de firmas con política. No confiar en regex buscando /ByteRange en bytes arbitrarios, ya que puede aparecer dentro de streams/comentarios o varias revisiones. No usar renderizado visual como prueba de cobertura.

Errores potenciales: recursos fuera de rango, diccionarios ambiguos, xref inconsistente, /Prev circular, /Contents indirecto donde perfil no lo permite, varios campos con mismo nombre, discrepancia entre visor y validador. Son riesgos de parsing y semántica que se comprueban con corpus de regresión autorizado y validadores reconocidos; no se crean documentos de engaño ni se prueban lectores de terceros. Se rechaza toda modificación de una fixture, incluso un byte al final, por política deliberada. No equivale a regla universal sobre cambios posteriores.

## 5. Práctica

[J](laboratorios/J-pdf.md) construye ambas variantes, comprueba rango, verifica dos positivos, cambio de palabra, bytes añadidos y perfil incorrecto; pdfsig opcional. Observa que firma puede ser invisible y aun así válida matemáticamente. Genera de nuevo la fixture: firma, serial y huella pueden variar; el contenido antes de la firma y la estructura fija se mantienen iguales. No se crea PDF productivo ni se modifica archivo externo.

Siguiente: [PAdES y revisiones](10-pades.md).
