# 11. RFC 3161: autoridad de sellado de tiempo, solicitud, respuesta y verificación

**Objetivo:** generar y verificar una respuesta RFC 3161 local sobre información propia y explicar qué demuestra realmente. RFC 3161 y RFC 5816 (R175).

## 1. Por qué no basta la fecha del documento

En un PDF firmado puede existir fecha /M y en CMS signingTime. El firmante controla su reloj, por lo que esa fecha es una declaración firmada (o metadata no cubierta), no necesariamente evidencia de una fuente independiente. La hora del servidor recibida por aplicación y registros de correo también son evidencia operativa, cuya fiabilidad depende de controles y trazabilidad. Una TSA confiable puede afirmar que el digest presentado ya existía a una fecha bajo su política y precisión. No prueba que alguien leyó/aceptó documento, ni que se creó exactamente a esa hora, ni necesariamente qué contenido semántico representa. Un token válido sobre digest X no acredita otro contenido Y aunque timestamp SEA válido para X.

RFC 3161 contempla TimeStampReq y TimeStampResp. Simplificación de ASN.1:
```text
TimeStampReq:
  version (1)
  messageImprint = {hashAlgorithm, hashedMessage OCTET STRING}
  reqPolicy OPTIONAL, nonce OPTIONAL, certReq BOOLEAN DEFAULT FALSE
  extensions OPTIONAL

TimeStampResp:
  status PKIStatusInfo
  timeStampToken OPTIONAL (CMS SignedData)
    eContentType id-ct-TSTInfo
    TSTInfo: version, policy, messageImprint, serialNumber,
             genTime, accuracy OPTIONAL, ordering, nonce OPTIONAL,
             tsa OPTIONAL, extensions
```

El cliente puede calcular digest del documento localmente y enviar solo messageImprint; la TSA no necesita leer documento. Digest no es cifrado o anonimización; un adversario con diccionario de contenidos previsibles puede calcular hashes, y metadatos de solicitud también tienen sensibilidad. Timestamp de documento puede cubrir bytes del archivo/revisión; timestamp de firma CMS (RFC 3161 apéndice A) usa digest del valor de signature de SignerInfo (octetos de firma, no digerir todo PDF indistintamente). Un timestamp de firma permite mostrar que esa firma ya existía a genTime bajo supuestos de confianza y ausencia de algoritmos comprometidos, no prueba fecha exacta en que firmante realizó su acción. 

## 2. Ciclo de petición

El cliente define algoritmo hash y longitud correcta de hashedMessage (SHA-256, 32), política si la requiere, nonce aleatorio para relacionar respuesta con petición, y certReq si quiere cert TSA incluido. TSA verifica parámetros soportados, genera serial único bajo su autoridad, toma fuente temporal confiable, declara genTime en UTC y valores de precisión/ordering según política y firma TSTInfo en CMS con clave dedicada. El estado de respuesta distingue concedido, concedido con modificaciones, rechazo u otros estados; no tratar estado no exitoso sin token como timestamp. 
genTime puede llevar fracciones según precisión. Accuracy permite representar ventana de incertidumbre (p.ej. segundos, milisegundos, microsegundos). No confundir resolución del reloj (cuántos decimales) con exactitud real. Si dos timestamps de distintos TSA tienen ventanas superpuestas, orden temporal exacto no necesariamente demostrable; ordering tiene semántica específica de política. En aula usamos accuracy=1 segundo como valor de configuración, no medición certificada; reloj de sistema de pruebas, no fuente acreditada.

## 3. Verificación

[1] Analizar respuesta y estado; token CMS/TSTInfo de tipo correcto. [2] Comparar algoritmo y digest contra datos que se quiere acreditar. [3] Comparar nonce con consulta original y política requerida, cuando se solicitó; comparar digest solamente no comprueba nonce. [4] Validar firma TSA, vínculo de certificado ESS y cadena conforme al propósito timeStamping, EKU crítica y dedicada, política/ancla local adecuada. [5] Evaluar estado, seguridad y vigencia de TSA en referencia apropiada, y origen/precisión temporal. [6] Registrar token DER, petición, digest y reporte junto con original. Si política no coincide o firma válida de otra autoridad, no aceptar automáticamente. 
Si una TSA tiene privada comprometida, puede emitir declaraciones temporales no fiables. Certificado válido no blinda proceso de generación. Gobernanza, sincronización, custodia, revocación, auditoría y acreditación del prestador forman parte de confianza. Para preservación a largo plazo, renovar prueba temporal antes de degradación de algoritmos y evidencias; no esperar hasta que ya no se pueda demostrar estado (lección 12).

## 4. Laboratorio real con OpenSSL

timestamp.py crea root y hoja TSA EC P-256, exporta hoja temporal, genera query con openssl ts -query -data doc.bin -sha256 -cert -tspolicy OID de documentación 1.3.6.1.4.1.32473.1.1 (arco reservado de ejemplo). OpenSSL crea nonce de consulta; segunda consulta sobre mismo contenido tiene nonce diferente. Configuración local incluye serial de aula y archivo de política, signer_digest sha256, digests sha256, ess_cert_id_alg sha256, ordering y accuracy, cadena. ts -reply usa clave local para generar respuesta; ninguna conexión HTTP. ts -verify recibe CAfile raíz propia, CApath temporal vacío, untrusted certificado de hoja y queryfile o data. Esta CLI 3.5 no acepta -no-CApath/-no-CAstore para ts; no copiamos ciegamente las opciones de cms. Se verifica resultado por retorno; no se usa almacén raíz instalado en sistema ni se confía en una raíz incluida por tercero; el caso otra raíz genera rechazo. Se limita al laboratorio generado y política local, no es un cliente general TSP seguro.

Verificación observada: consulta correcta y datos correctos True; bytes alterados, segunda consulta mismo contenido/nonce diferente, CA ajena False. La verificación con -data confirma imprint y token, no nonce original; con -queryfile permite contrastar petición y respuesta. Para un flujo real conserva request y token exactos, decide plazos, manejo de reintento y política cuando servicio no disponible. Si TSA falla no generar token falso ni rebajar resultado como si tiempo confiable existiera, sino estado pendiente/indeterminado explícito.

La Ley 19.799 distingue fechado electrónico otorgado por prestador acreditado para ciertos efectos probatorios (lección 13). Nuestro token local demuestra protocolo y validación matemática, no fechado acreditado chileno. La configuración de accuracy local tampoco es certificación de tiempo.

**Práctica:** [K](laboratorios/K-timestamp.md). Verifica cinco resultados, explica diferencia entre signingTime, genTime y momento del negocio. No modificar reloj ni consultar TSA pública.
Siguiente: [validación histórica](12-validacion-historica.md).
