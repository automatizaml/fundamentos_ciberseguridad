# Anexo E — Catálogo de comandos OpenSSL, Python, PDFsig y pruebas

Todos se ejecutan desde la carpeta del módulo, sobre datos de aula o consultas de capacidad. Los wrappers crean y eliminan directorios privados y no admiten destinos de terceros; nunca rellenes con credenciales productivas. Se probó Python 3.12.16, OpenSSL CLI 3.5.10 y Poppler del registro. En cada prueba negativa, el wrapper devuelve código 0 si el proceso hijo falló como se esperaba. No confundirlo con firma/certificado válidos.

| Comando | Tarea | Evidencia |
|---|---|---|
| `python3 -B codigo/archivo.py` | Demostración archivo | Ejecutado rc 0 |
| `python3 -B codigo/cades.py` | Demostración cades | Ejecutado rc 0 |
| `python3 -B codigo/canon.py` | Demostración canon | Ejecutado rc 0 |
| `python3 -B codigo/cli.py` | Demostración cli | Ejecutado rc 0 |
| `python3 -B codigo/cms.py` | Demostración cms | Ejecutado rc 0 |
| `python3 -B codigo/ecdsa_formato.py` | Demostración ecdsa_formato | Ejecutado rc 0 |
| `python3 -B codigo/edwards.py` | Demostración edwards | Ejecutado rc 0 |
| `python3 -B codigo/evidencia.py` | Demostración evidencia | Ejecutado rc 0 |
| `python3 -B codigo/firmas.py` | Demostración firmas | Ejecutado rc 0 |
| `python3 -B codigo/flujo.py` | Demostración flujo | Ejecutado rc 0 |
| `python3 -B codigo/hibrido.py` | Demostración hibrido | Ejecutado rc 0 |
| `python3 -B codigo/jws.py` | Demostración jws | Ejecutado rc 0 |
| `python3 -B codigo/merkle.py` | Demostración merkle | Ejecutado rc 0 |
| `python3 -B codigo/migracion.py` | Demostración migracion | Ejecutado rc 0 |
| `python3 -B codigo/pdf_firma.py` | Demostración pdf_firma | Ejecutado rc 0 |
| `python3 -B codigo/pki_firma.py` | Demostración pki_firma | Ejecutado rc 0 |
| `python3 -B codigo/pq_firma.py` | Demostración pq_firma | Ejecutado rc 0 |
| `python3 -B codigo/pq_kem.py` | Demostración pq_kem | Ejecutado rc 0 |
| `python3 -B codigo/pss.py` | Demostración pss | Ejecutado rc 0 |
| `python3 -B codigo/reticulo.py` | Demostración reticulo | Ejecutado rc 0 |
| `python3 -B codigo/timestamp.py` | Demostración timestamp | Ejecutado rc 0 |
| `python3 -B codigo/validacion.py` | Demostración validacion | Ejecutado rc 0 |
| `python3 -B codigo/cli.py dgst-sha256` | digest: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py ec-positive` | ec: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py ec-changed` | ec: proceso hijo rechazo esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py rsa-positive` | rsa: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py rsa-changed` | rsa: proceso hijo rechazo esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py rsa-altered` | rsa: proceso hijo rechazo esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py ed-positive` | ed: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py ed-changed` | ed: proceso hijo rechazo esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py ed-altered` | ed: proceso hijo rechazo esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py cert-subject` | cert: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py cert-issuer` | cert: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py cert-dates` | cert: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py cert-fingerprint` | cert: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py cert-serial` | cert: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py cert-ku` | cert: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py cert-checkend` | cert: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py cert-checkend-late` | cert: proceso hijo rechazo esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py verify-signer` | cert: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py verify-wrong-purpose` | cert: proceso hijo rechazo esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py cms-print` | cms: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py cms-asn1` | cms: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py cms-positive` | cms: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py cms-changed` | cms: proceso hijo rechazo esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py cms-attached` | cms: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py cades-positive` | cms: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py cades-missing-ess` | cms: proceso hijo rechazo esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py ts-query-text` | time: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py ts-reply-text` | time: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py ts-verify-query` | time: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py ts-verify-data` | time: proceso hijo éxito esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py ts-verify-changed` | time: proceso hijo rechazo esperado | Ejecutado rc 0 |
| `python3 -B codigo/cli.py ts-nonce-mismatch` | time: proceso hijo rechazo esperado | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k Archive -v` | Regresión del grupo Archive | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k CAdES -v` | Regresión del grupo CAdES | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k CLI -v` | Regresión del grupo CLI | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k CMS -v` | Regresión del grupo CMS | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k Canon -v` | Regresión del grupo Canon | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k ECDSA -v` | Regresión del grupo ECDSA | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k Evidence -v` | Regresión del grupo Evidence | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k Hybrid -v` | Regresión del grupo Hybrid | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k JWS -v` | Regresión del grupo JWS | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k KEM -v` | Regresión del grupo KEM | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k Merkle -v` | Regresión del grupo Merkle | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k Migration -v` | Regresión del grupo Migration | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k PDF -v` | Regresión del grupo PDF | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k PKI -v` | Regresión del grupo PKI | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k PQSign -v` | Regresión del grupo PQSign | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k PSS -v` | Regresión del grupo PSS | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k Policy -v` | Regresión del grupo Policy | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k Ring -v` | Regresión del grupo Ring | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k Signatures -v` | Regresión del grupo Signatures | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k TSA -v` | Regresión del grupo TSA | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -k Workflow -v` | Regresión del grupo Workflow | Ejecutado rc 0 |
| `python3 -B -m unittest discover -s tests -v` | Suite completa | Ejecutado rc 0 |
| `python3 --version` | Versión Python | Ejecutado rc 0 |
| `python3 -B -c "import cryptography;print(cryptography.__version__)"` | Versión cryptography | Ejecutado rc 0 |
| `python3 -B -c "import ssl;print(ssl.OPENSSL_VERSION)"` | OpenSSL de Python | Ejecutado rc 0 |
| `python3 -B -c "from cryptography.hazmat.backends.openssl import backend;print(backend.openssl_version_text())"` | Backend de cryptography | Ejecutado rc 0 |
| `openssl version` | Versión CLI | Ejecutado rc 0 |
| `openssl version -a` | Metadatos compilación | Ejecutado rc 0 |
| `openssl list -providers` | Providers cargados (no certificación) | Ejecutado rc 0 |
| `openssl list -signature-algorithms` | Algoritmos de firma disponibles | Ejecutado rc 0 |
| `openssl list -kem-algorithms` | Algoritmos de encapsulación disponibles | Ejecutado rc 0 |
| `openssl list -public-key-algorithms` | Algoritmos de clave pública listados | Ejecutado rc 0 |
| `openssl list -digest-algorithms` | Algoritmos digest listados (no todos permitidos) | Ejecutado rc 0 |
| `openssl list -objects` | OID reconocidos | Ejecutado rc 0 |
| `openssl genpkey -help` | Sintaxis de generación, no genera claves | Ejecutado rc 0 |
| `openssl pkey -help` | Sintaxis para claves | Ejecutado rc 0 |
| `openssl pkeyutl -help` | Sintaxis firma/KEM | Ejecutado rc 0 |
| `openssl dgst -help` | Sintaxis hash y firma | Ejecutado rc 0 |
| `openssl cms -help` | Sintaxis CMS | Ejecutado rc 0 |
| `openssl ts -help` | Sintaxis TSP | Ejecutado rc 0 |
| `openssl x509 -help` | Sintaxis certificado | Ejecutado rc 0 |
| `openssl verify -help` | Sintaxis validación ruta | Ejecutado rc 0 |
| `openssl asn1parse -help` | Sintaxis ASN.1 | Ejecutado rc 0 |
| `pdfsig -v` | Versión Poppler, sin archivo ni validación externa | Ejecutado rc 0 |

**Total: 98 comandos ejecutados**, sin contar dos veces las recetas de sintaxis debajo. La instalación de dependencias no se ejecutó; ya estaban disponibles. No seleccionar algoritmo solo porque aparece en list.

## Sintaxis interna de las prácticas (referencia, no comandos independientes)

Los archivos de ejemplo son creados y destruidos por el wrapper. Los nombres siguientes ilustran las opciones efectivamente empleadas. Para reproducir, usa la invocación segura anterior en vez de copiar rutas a documentos reales.

| Operación | Sintaxis interna (OpenSSL, argumentos) | Interpretación |
|---|---|---|
| Digest | `dgst -sha256 msg.bin` | SHA256 no autentica; mensaje sintético |
| Crear RSA efímera | `genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:2048 -out key.pem` | Archivo temporal |
| Crear EC efímera | `genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-256 -out key.pem` | Curva P-256 |
| Crear Ed efímera | `genpkey -algorithm ED25519 -out key.pem` | Firma, no X25519 |
| Extraer pública | `pkey -in key.pem -pubout -out pub.pem` | Pública; no -text sobre privada |
| Firmar PSS | `pkeyutl -sign -rawin -digest sha256 -inkey key.pem -in msg.bin -out sig.bin -pkeyopt rsa_padding_mode:pss -pkeyopt rsa_pss_saltlen:32 -pkeyopt rsa_mgf1_md:sha256` | Parámetros acordados |
| Verificar PSS | `pkeyutl -verify -rawin -digest sha256 -pubin -inkey pub.pem -in msg.bin -sigfile sig.bin -pkeyopt rsa_padding_mode:pss -pkeyopt rsa_pss_saltlen:32 -pkeyopt rsa_mgf1_md:sha256` | Retorno hijo y clave esperada |
| Firmar Ed | `pkeyutl -sign -rawin -inkey key.pem -in msg.bin -out sig.bin` | Sin digest externo |
| Verificar Ed | `pkeyutl -verify -rawin -pubin -inkey pub.pem -in msg.bin -sigfile sig.bin` | Misma entrada |
| KU/EKU | `x509 -in leaf.pem -noout -ext keyUsage,extendedKeyUsage` | Inspección |
| Huella | `x509 -in leaf.pem -noout -sha256 -fingerprint` | Metadatos públicos |
| Fecha | `x509 -in leaf.pem -noout -dates` | Validez, no tiempo del acto |
| Propósito | `verify -CAfile root.pem -no-CApath -no-CAstore -purpose smimesign leaf.pem` | Ruta y propósito |
| Propósito TSA | `verify -CAfile root.pem -no-CApath -no-CAstore -purpose timestampsign leaf.pem` | Debe fallar hoja firmante |
| CMS estructura | `cms -cmsout -inform DER -in sig.der -print` | No concluye confianza |
| ASN1 | `asn1parse -inform DER -in sig.der -i` | No verifica firma |
| CMS detached | `cms -verify -binary -inform DER -in sig.der -content msg.bin -CAfile root.pem -no-CApath -no-CAstore -purpose smimesign -signer observed.pem -out out.bin` | cms.py añade pin de firmante y bytes recuperados |
| Firma CAdES | `cms -sign -binary -in msg.bin -signer leaf.pem -inkey leaf.key -md sha256 -cades -outform DER -out sig.der` | Vinculación ESS, no conformidad total |
| Verificar ESS | `cms -verify -cades -binary -inform DER -in sig.der -content msg.bin -CAfile root.pem -no-CApath -no-CAstore -purpose smimesign -signer verified.pem -out out.bin` | Requisito ESS, comparación de certificado en cades.py |
| TSP consulta | `ts -query -data doc.bin -sha256 -cert -tspolicy 1.3.6.1.4.1.32473.1.1 -out req.tsq` | OID documental de aula |
| TSP respuesta | `ts -reply -config tsa.cnf -queryfile req.tsq -out resp.tsr` | TSA local, sin red |
| TSP verificación | `ts -verify -in resp.tsr -CAfile root.pem -CApath empty -untrusted leaf.pem -queryfile req.tsq` | Nonce + digest |
| TSP inspección | `ts -reply -in resp.tsr -text` | No valida confianza |
| ML-DSA keygen | `genpkey -algorithm ML-DSA-44 -out key.pem` | Solo laboratorio |
| ML-DSA firma | `pkeyutl -sign -rawin -inkey key.pem -in msg.bin -out sig.bin` | Firma cruda, no CMS |
| ML-DSA verify | `pkeyutl -verify -rawin -pubin -inkey pub.pem -in msg.bin -sigfile sig.bin` | Verifica pública propia |
| SLH keygen | `genpkey -algorithm SLH-DSA-SHA2-128s -out key.pem` | Comparar tamaños, no despliegue |
| KEM keygen | `genpkey -algorithm ML-KEM-768 -out key.pem` | Clave de decapsulación temporal |
| KEM encaps | `pkeyutl -encap -pubin -inkey pub.pem -out ct.bin -secret a.bin` | Ciphertext público, secreto privado |
| KEM decaps | `pkeyutl -decap -inkey key.pem -in ct.bin -secret b.bin` | Comparación booleana local, nunca cat secreto |

PDFsig se invoca opcionalmente con -nocert -no-ocsp sobre PDF propia para corroborar **solo** matemática, no confianza. El wrapper PDF verifica ancla/firmante por separado. No usar ese modo para aprobar documentos reales. No se ejecutaron comandos contra CA pública, servicio de sellado, Nginx, HSM ni cliente externo.
