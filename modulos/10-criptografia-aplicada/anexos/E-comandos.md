# Anexo E — Catálogo de comandos Python, OpenSSL y plataforma

[Índice](../README.md)

Desde la carpeta del módulo. Consultas locales, datos públicos y programas efímeros; no generan claves persistentes ni ejecutan redes. **No introducir contraseñas, claves reales o rutas a documentos reales en argumentos CLI.** Los dos HMAC llevan una clave pública de vector RFC 4231. El comando openssl enc no admite GCM/CCM y no debe emplearse como sustituto AEAD; se consulta solo su ayuda. No ejecutar opciones de exportación de claves, cifrado de disco, generación de claves en archivos ni instalación global. Las consultas de proveedores no certifican FIPS.

Los comandos Linux se ejecutaron en Python 3.12.16, cryptography 50.0.0 y binario OpenSSL 3.5.10. Plataforma adicional no verificada. Para configurar dependencia utiliza un venv aislado siguiendo README; no instalar desde Internet como parte de las pruebas.

## Inventario y documentación

| Comando | Interpretación y evidencia |
|---|---|
| `python3 --version` | Versión del intérprete; exit 0 |
| `python3 -B -c "import cryptography; print(cryptography.__version__)"` | Versión de biblioteca; exit 0 |
| `python3 -B -c "import ssl; print(ssl.OPENSSL_VERSION)"` | OpenSSL de ssl Python; exit 0 |
| `python3 -B -c "from cryptography.hazmat.backends.openssl.backend import backend; print(backend.openssl_version_text())"` | Backend efectivo de cryptography; exit 0 |
| `openssl version` | Binario CLI, puede diferir del backend; exit 0 |
| `openssl list -providers` | Proveedores activos del binario; no prueba FIPS; exit 0 |
| `openssl list -digest-algorithms` | Inventario de digests; exit 0 |
| `openssl list -cipher-algorithms` | Inventario, no recomendación de todos; exit 0 |
| `openssl list -kdf-algorithms` | KDF disponibles; exit 0 |
| `openssl list -mac-algorithms` | MAC disponibles; exit 0 |
| `openssl dgst -help` | Consultar sintaxis y flags; exit 0 |
| `openssl enc -help` | Solo ayuda de modo legacy, no usar para AEAD; exit 0 |
| `openssl mac -help` | Ayuda de MAC; exit 0 |
| `openssl kdf -help` | Ayuda de KDF; exit 0 |
| `openssl pkey -help` | Ayuda de manejo de claves; no exportar privadas; exit 0 |
| `openssl pkeyutl -help` | Ayuda RSA/operaciones, no cifrar datos reales; exit 0 |
| `python3 -B -m pydoc hashlib` | API de hash; exit 0 |
| `python3 -B -m pydoc hmac.compare_digest` | Comparación de etiquetas; exit 0 |
| `python3 -B -m pydoc cryptography.hazmat.primitives.ciphers.aead.AESGCM` | AEAD biblioteca; exit 0 |
| `python3 -B -m pydoc cryptography.hazmat.primitives.kdf.argon2.Argon2id` | KDF memoria; exit 0 |

## Consultas sobre bytes públicos

| Comando | Interpretación y evidencia |
|---|---|
| `printf %s abc \| openssl dgst -sha256` | Vector SHA256 sin salto; exit 0 |
| `printf %s abc \| openssl dgst -sha512` | Vector SHA512; exit 0 |
| `printf %s abc \| openssl dgst -sha3-256` | Vector SHA3-256; exit 0 |
| `printf %s abc \| openssl dgst -sha3-512` | Vector SHA3-512; exit 0 |
| `printf %s abc \| openssl dgst -shake128 -xoflen 16` | XOF 16 bytes; exit 0 |
| `printf %s abc \| sha256sum` | GNU SHA256 de stdin; exit 0 |
| `printf %s abc \| shasum -a 256` | Herramienta shasum; Linux validado; exit 0 |
| `printf %s abc \| shasum -a 512` | SHA512 con shasum; exit 0 |
| `printf 'abc\n' \| openssl dgst -sha256` | Salto cambia digest; exit 0 |
| `printf %s abc \| openssl base64 -A` | Representación no cifrado; exit 0 |
| `printf %s YWJj \| openssl base64 -d -A` | Decodifica texto público abc; exit 0 |
| `printf %s 'Hi There' \| openssl dgst -sha256 -mac HMAC -macopt hexkey:0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b` | Clave RFC pública de 20 bytes, no poner secretos en CLI; vector b0344c61…cff7 |
| `printf %s 'Hi There' \| openssl mac -digest SHA256 -macopt hexkey:0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b HMAC` | Mismo vector RFC público; vector b0344c61…cff7 |
| `python3 -B -c "import hashlib; print(hashlib.sha256(b'abc').hexdigest())"` | Contraste con Python; exit 0 |
| `python3 -B -c "import hashlib; print(hashlib.shake_128(b'abc').hexdigest(16))"` | Contraste XOF; exit 0 |
| `python3 -B -c "import base64; print(base64.b64encode(b'abc').decode())"` | Contraste codificación; exit 0 |

## Programas de laboratorio

| Comando | Interpretación y evidencia |
|---|---|
| `python3 -B codigo/sha_traza.py` | Ejecuta sha_traza exclusivamente con datos de aula; exit 0 |
| `python3 -B codigo/representacion.py` | Ejecuta representacion exclusivamente con datos de aula; exit 0 |
| `python3 -B codigo/integridad.py` | Ejecuta integridad exclusivamente con datos de aula; exit 0 |
| `python3 -B codigo/mac.py` | Ejecuta mac exclusivamente con datos de aula; exit 0 |
| `python3 -B codigo/aes_ronda.py` | Ejecuta aes_ronda exclusivamente con datos de aula; exit 0 |
| `python3 -B codigo/modos.py` | Ejecuta modos exclusivamente con datos de aula; exit 0 |
| `python3 -B codigo/gcm_campo.py` | Ejecuta gcm_campo exclusivamente con datos de aula; exit 0 |
| `python3 -B codigo/chacha_traza.py` | Ejecuta chacha_traza exclusivamente con datos de aula; exit 0 |
| `python3 -B codigo/aead.py` | Ejecuta aead exclusivamente con datos de aula; exit 0 |
| `python3 -B codigo/nonce.py` | Ejecuta nonce exclusivamente con datos de aula; exit 0 |
| `python3 -B codigo/kdf.py` | Ejecuta kdf exclusivamente con datos de aula; exit 0 |
| `python3 -B codigo/passwords.py` | Ejecuta passwords exclusivamente con datos de aula; exit 0 |
| `python3 -B codigo/hibrido_rsa.py` | Ejecuta hibrido_rsa exclusivamente con datos de aula; exit 0 |
| `python3 -B codigo/intercambio.py` | Ejecuta intercambio exclusivamente con datos de aula; exit 0 |
| `python3 -B codigo/envelope.py` | Ejecuta envelope exclusivamente con datos de aula; exit 0 |
| `python3 -B codigo/presupuesto.py` | Ejecuta presupuesto exclusivamente con datos de aula; exit 0 |

## Pruebas y diagnóstico

| Comando | Interpretación y evidencia |
|---|---|
| `python3 -B -m unittest discover -s tests -v` | Suite integral: 148 tests; verificado 148 tests |
| `python3 -B -m unittest discover -s tests -v -k Hash` | Selección de tests Hash; verificar conteo >0; verificado 8 tests |
| `python3 -B -m unittest discover -s tests -v -k Integrity` | Selección de tests Integrity; verificar conteo >0; verificado 10 tests |
| `python3 -B -m unittest discover -s tests -v -k Mac` | Selección de tests Mac; verificar conteo >0; verificado 14 tests |
| `python3 -B -m unittest discover -s tests -v -k AES` | Selección de tests AES; verificar conteo >0; verificado 12 tests |
| `python3 -B -m unittest discover -s tests -v -k Modes` | Selección de tests Modes; verificar conteo >0; verificado 7 tests |
| `python3 -B -m unittest discover -s tests -v -k GHASH` | Selección de tests GHASH; verificar conteo >0; verificado 8 tests |
| `python3 -B -m unittest discover -s tests -v -k ChaCha` | Selección de tests ChaCha; verificar conteo >0; verificado 4 tests |
| `python3 -B -m unittest discover -s tests -v -k AEAD` | Selección de tests AEAD; verificar conteo >0; verificado 14 tests |
| `python3 -B -m unittest discover -s tests -v -k Nonce` | Selección de tests Nonce; verificar conteo >0; verificado 7 tests |
| `python3 -B -m unittest discover -s tests -v -k KDF` | Selección de tests KDF; verificar conteo >0; verificado 9 tests |
| `python3 -B -m unittest discover -s tests -v -k Password` | Selección de tests Password; verificar conteo >0; verificado 12 tests |
| `python3 -B -m unittest discover -s tests -v -k RSA` | Selección de tests RSA; verificar conteo >0; verificado 8 tests |
| `python3 -B -m unittest discover -s tests -v -k Exchange` | Selección de tests Exchange; verificar conteo >0; verificado 6 tests |
| `python3 -B -m unittest discover -s tests -v -k Envelope` | Selección de tests Envelope; verificar conteo >0; verificado 15 tests |
| `python3 -B -m unittest discover -s tests -v -k Representation` | Selección de tests Representation; verificar conteo >0; verificado 7 tests |
| `python3 -B -m unittest discover -s tests -v -k Capacity` | Selección de tests Capacity; verificar conteo >0; verificado 7 tests |

## Equivalencias no probadas

| Comando | Interpretación y evidencia |
|---|---|
| `py -3 --version` | Windows con launcher; no ejecutado |
| `py -3 -B -m unittest discover -s tests -v` | Windows con Python y dependencia; no ejecutado |
| `python3 -B -m unittest discover -s tests -v` | Equivalencia macOS con dependencia; no ejecutado |
| `$env:PYTHONPATH = "codigo"; py -3 -B` | Windows PowerShell: variable solo de sesión; sal de intérprete y quita variable; no ejecutado |
| `Remove-Item Env:PYTHONPATH` | PowerShell, solo si fue creada por el ejercicio y no existía antes; no ejecutado |

**Total: 74 comandos, 69 ejecutados y 5 equivalencias no ejecutadas.** Las selecciones de pruebas se solapan; no sumarlas como casos nuevos.
