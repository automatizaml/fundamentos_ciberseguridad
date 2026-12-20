# 05. Bytes, normalización, canonización y dominios de firma

**Objetivo:** diseñar el objeto protegido para evitar discrepancias de serialización y contexto. Revisa RFC 8785 (JCS), RFC 4648 y RFC 8259 (R172).

## 1. Semántica y representación

Dos JSON pueden representar datos equivalentes: {"a":1,"b":2} y { "b": 2, "a": 1 }. Sus bytes difieren y un digest sobre archivo difiere. Para un registro de negocio queremos que dos implementaciones puedan reconstruir los mismos bytes mediante un perfil definido; para un PDF original normalmente queremos proteger bytes precisos, no normalizar ni reescribir archivo. La elección se hace antes de firmar y queda documentada. Re-empaquetar un objeto firmado, cambiar metadatos, recomprimir streams PDF o alterar fin de línea puede invalidar firma incluso si lo visual parece a simple vista equivalente.

Unicode es un ejemplo: «é» puede representarse como U+00E9 o como U+0065 + U+0301. Se ven iguales, los bytes UTF-8 y hashes no necesariamente coinciden. Los perfiles de canonicalización establecen reglas específicas; no imponer NFC sobre toda entrada sin contrato. JCS requiere reglas ECMAScript para números y orden de propiedades conforme al estándar, y no añade normalización Unicode. No basta json.dumps(sort_keys=True) para afirmar conformidad JCS. Duplicados de nombre pueden ser interpretados de manera diferente por parsers; números flotantes, -0, NaN, precisión de enteros grandes y formato exponencial también.

Nuestro canon.py define un perfil reducido: ASCII imprimible, claves strings únicas, enteros exactos hasta 2^53−1, bool/null/list/dict, tamaños y profundidad acotados, sin floats, no Unicode. Canonical serializa con orden ASCII fijo y separadores sin espacios. parse usa object_pairs_hook para rechazar duplicados desde la lista de pares producida por parser, antes de convertir a diccionario; chequear después sería demasiado tarde. Es un ejemplo de contrato de serialización y rechazo; no sustituye RFC 8785 completo, y no cubre payload con nombres reales en español. Encabezado y payload deben seguir el perfil en ambos extremos.

## 2. Contexto: no firmar una concatenación ambigua

Supón manifest tenant=A, doc=BC, sin delimitador. Concatenar b'A'+b'BC' produce lo mismo que b'AB'+b'C'. No es colisión criptográfica, es ambigüedad del encoding anterior al hash. Usar separador arbitrario tampoco basta si separador permitido dentro de campos. Definir framing inequívoco:

```text
frame(domain, fields):
  uint32be(len(domain)) || domain ||
  uint32be(len(f1)) || f1 ||
  uint32be(len(f2)) || f2 || ...
```

Perfil fija orden, número/campos, dominio y tamaño; el parser futuro debe consumir la entrada completa y rechazar sobrantes. Las longitudes son bytes, no caracteres ni unidades UTF-16. Frame(d=doc-v1, a=ab, b=c) tiene prefijo para cada unidad: 00000006 646f632d7631 00000002 6162 00000001 63. Si a=a y b=bc cambia la longitud y bytes. domain se firma junto con datos; documento aceptado no puede ser interpretado como orden de pago si el otro protocolo exige otro prefijo. No confiar solo en el nombre de función o endpoint para separación cuando el mismo algoritmo usa misma clave. Idealmente separar claves por roles además de separación de dominio.

## 3. Manifiesto firmado

Diseño orientativo para aprobación de versión:
- schema/domain y política de serialización;
- tenant_id, doc_id, revision y digest del original exacto;
- tipo/purpose de operación y texto o digest de texto de consentimiento;
- principal autenticado y relación de representación/rol;
- ID del evento, contexto y referencia temporal;
- algoritmo y clave obtenidos de política/verificador, no elegir por valores sin confianza.

La firma del manifiesto acredita integridad de todos esos bytes. Para validar archivo, recalcular digest desde almacenamiento, comparar identidad/versión y verificar firma con clave confiable. Si el manifesto declara doc_id correcto pero bytes cambiados, digest diverge. Si los bytes coinciden pero otro tenant, contexto diverge. Si clave de servicio firma una afirmación falsa, validación matemática no soluciona veracidad; controles del flujo siguen necesarios. No agregar secretos personales innecesarios al manifiesto público. Un hash de dato de baja entropía (p. ej. identificador nacional) puede permitir inferencia; no tratarlo como anonimización.

## 4. Base64 y base64url

Base64 (RFC 4648) codifica tres bytes en cuatro caracteres. Padding '=' para longitud no múltiplo de 3. Base64url sustituye + y / por - y _ y algunos protocolos omiten padding; las reglas deben ser uniformes. Los bytes de firma no son una cadena UTF-8 cualquiera. El hash de representación PEM o base64 no es la huella DER del certificado. Verifica que decodificación es canónica si el perfil lo exige: rechazar caracteres fuera de alfabeto, padding no permitido y bits no canónicos. Convertir varias representaciones de entrada a una nueva antes de verificar puede ocultar ambigüedades; JWS verifica exactamente segmento textual protegido.

Firmar texto de digest hex y firmar sus 32 bytes son entradas distintas: "5f..." en ASCII 64 bytes contra digest 32 bytes. En CMS, messageDigest es OCTET STRING que guarda digest crudo, no hex. En una API, documenta si campo usa hex/base64url, algoritmo, ancho y casing. Evita conversiones automáticas que cambian el objeto firmado.

**Práctica:** [E](laboratorios/E-canon.md), reproduce JSON con orden de claves distinto, negativos duplicado/float/Unicode, framing de dos pares ambiguos. Usa únicamente caracteres de aula. Para un producto real, seleccionar biblioteca de JCS conforme con pruebas interlenguaje o firmar bytes de payload exactos.

Siguiente: [JWS](06-jws.md).
