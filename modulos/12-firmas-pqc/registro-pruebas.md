# Registro técnico de pruebas — 20 de diciembre de 2026

[Volver al módulo](README.md).

- Distribución: entorno Linux x86_64; Python 3.12.16; OpenSSL CLI y módulo ssl 3.5.10; cryptography 50.0.0 (backend OpenSSL 4.0.1); Poppler pdfsig 25.03.0.
- **197 pruebas unittest aprobadas, sin saltos**, última ejecución: `Ran 197 tests in 3.040s / OK`. Tiempo de una ejecución, no benchmark.
- 22 programas autónomos ejecutados, más aula.py de utilidades. 22 prácticas; sus bloques de comprobación se ejecutaron. 357 expresiones de los cuatro anexos evaluadas; 98 comandos del catálogo E ejecutados con resultado esperado, incluidos casos negativos encapsulados (el wrapper sale 0 cuando el proceso hijo rechaza). 24 recetas con referencia a pruebas o decisiones.
- Instalación de paquetes no ejecutada (dependencia ya disponible). Sin prueba en Windows/macOS ni con otro proveedor OpenSSL.

| Área | Evidencia real |
|---|---|
| Clásica | RSA-PSS, ECDSA P-256, Ed25519: firmas legítimas, mensajes modificados, claves ajenas. PSS inspección de codificación; vector RFC8032. |
| Formatos | DER/r∥s, JWS Ed25519 de perfil restringido, canonización acotada; comprobación de duplicados y contextos. |
| PKI y CMS | Raíz efímera, hoja de firma y TSA; CMS attached/detached y ESS con OpenSSL. Firma y cadena/pin; no conformidad CAdES integral. |
| PDF | PDF mínima propia de 17.364 bytes; ByteRange (0,628,17014,350) en dos variantes CMS/ETSI.CAdES.detached; rechazo de edición y append. Poppler comprueba matemática con opciones de no validación de certificado, validación de cadena separada. No parser general ni conformidad PAdES integral. |
| Tiempo | RFC 3161 real con TSA de aula, verificación de datos/nonce y digest, rechazo de solicitud distinta o ancla ajena. Sin TSA acreditada, tiempo local. |
| Workflow | Modelo en memoria, bloqueo; ocho reintentos concurrentes, un evento; dos actores completan. Sin persistencia, RLS o integración SaaS. |
| Archivo | Manifiesto sellado y conjunto exacto; Merkle de aula con duplicación del último nodo, checkpoint liga el tamaño. No RFC 9162, archive timestamp ni POE normativa. |
| ML-KEM | 512/768/1024: ciphertext 768/1088/1568 bytes, secreto compartido 32 bytes, alteración longitud correcta produce secreto distinto, truncamiento rechazado. |
| ML-DSA | 44/65/87: 2420/3309/4627 bytes de firmas y pruebas positivas/negativas. |
| SLH-DSA | SHA2-128s/SHA2-128f/SHAKE-128s: 7856/17088/7856 bytes, firma y verificación reales. |
| Firma dual | Perfil de aula AND Ed25519 + ML-DSA-44; se exige ambas, mismo contexto y mensaje. No estándar híbrido. |

Las operaciones suceden localmente. Se usaron temporales privados POSIX y datos sintéticos; las claves de CA de Python se conservan en memoria, ciertas claves y secretos de aula se serializan temporalmente para CLI y se eliminan al cerrar. No hay garantía de borrado forense ni zeroization. Sin CA pública/TSA externa, HSM, servicios de producción, prueba de certificados postcuánticos de terceros, auditoría legal ni certificación de conformidad. Las fuentes normativas se revisaron por separado; una práctica criptográfica no determina la categoría jurídica de una firma.

Repetición: desde esta carpeta, `python3 -B -m unittest discover -s tests -v`. En caso de fallo de capacidad, registrar versión/proveedor y no relajar la política.
