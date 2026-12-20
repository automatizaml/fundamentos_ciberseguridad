# Módulo 10 — Criptografía aplicada: hash, MAC, cifrado y derivación de claves

[Programa](../../docs/programa.md) · [Anterior: matemática criptográfica](../09-matematica-criptografica/README.md) · [Inicio](../../README.md)

**Parte III: Criptografía · Nivel avanzado · Dedicación sugerida 60–75 horas (estimación no pilotada).**

Esta unidad profundiza especialmente en la construcción matemática y funcionamiento interno de las primitivas, su composición con APIs de criptografía mantenidas y la gestión de claves en infraestructura. El objetivo no es memorizar comandos ni construir criptografía propia para producción. Se trabaja desde las matemáticas del módulo 09 hasta controles verificables de cifrado/autenticación de documentos, credenciales y eventos de un SaaS multiempresa.

## Resultados de aprendizaje

- Calcular padding y expansión SHA-256 y una ronda; explicar esponja SHA-3 y longitud XOF; verificar integridad de bytes con una referencia de confianza.
- Derivar HMAC sobre datos públicos y verificar mensajes encuadrados; separar MAC de firma, cifrado, replay y autorización.
- Reconstruir S-box, MixColumns y expansión inicial AES-128; razonar modo de bloque y padding.
- Calcular GHASH de GCM y quarter-round de ChaCha20/Poly1305; usar AEAD de biblioteca para mensajes sintéticos y probar rechazos de AAD, tag, nonce y clave.
- Evaluar unicidad de nonce, límites, reinicios y concurrencia; distinguir probabilidad de seguridad total.
- Derivar HKDF, diferenciar KDF de contraseñas, verificar Argon2id, explicar PBKDF2, scrypt, parámetros, coste y actualización.
- Comprender OAEP, capacidad RSA, cifrado híbrido, acuerdo X25519 y autenticación de contexto; no confundir acuerdo con firma o HPKE.
- Diseñar almacenamiento por objeto con DEK/KEK, AES-KW, rotación, KMS/HSM, inventario y recuperación; explicar límites al proteger documentos y SaaS.

## Lecciones

| Lección | Núcleo técnico |
|---|---|
| [10.1](01-modelo-amenazas.md) | Propiedades formales, amenazas, contrato AEAD, límites de autorización |
| [10.2](02-sha256.md) | SHA-256: padding, schedule W, 64 rondas, Ch/Maj y feed-forward |
| [10.3](03-sha3-shake.md) | Keccak, esponja, θ,ρ,π,χ,ι, SHAKE |
| [10.4](04-integridad.md) | Hash incremental, representación, Merkle, manifiestos y confianza |
| [10.5](05-hmac.md) | HMAC ipad/opad, clave normalizada, framing, replay |
| [10.6](06-aes.md) | GF(256), S-box, ShiftRows, MixColumns, key schedule y traza completa de una ronda |
| [10.7](07-modos-bloques.md) | ECB, CBC, CTR, XTS, padding y composición |
| [10.8](08-gcm.md) | AES-GCM, H, J0, inc32, GHASH, GF(2^128), vector de tag |
| [10.9](09-chacha-poly.md) | ARX, 20 rondas, Poly1305 y formato AEAD RFC 8439 |
| [10.10](10-nonces.md) | Nonces, colisiones, presupuesto, concurrencia, snapshot y rollback |
| [10.11](11-hkdf.md) | HMAC Extract/Expand, PRK/OKM, separación de dominios |
| [10.12](12-password-kdf.md) | PBKDF2, scrypt ROMix, Argon2id, PHC, límites y upgrade |
| [10.13](13-rsa-oaep.md) | OAEP, MGF1, capacidad y cifrado híbrido RSA+AEAD |
| [10.14](14-x25519.md) | Curve25519, ECDH, transcript, autenticación y HPKE |
| [10.15](15-envelope.md) | AES-KW, DEK/KEK, KMS, rewrap, rotación y recuperación |
| [10.16](16-operacion-saas.md) | Diseño profesional, SaaS multiempresa, RLS, inventario y respuesta |

## Preparación del entorno

Requiere módulo 09, Python y programación básica. Para trazas, hashes y cálculo, biblioteca estándar donde corresponde. Para mecanismos reales de laboratorio se usa **cryptography** (dependencia justificada, no cifrado propio). Se verificó Python 3.12.16, cryptography 50.0.0 y backend OpenSSL 4.0.1; el binario CLI en Linux fue OpenSSL 3.5.10. No se afirma que el pin sea la última versión o que esté libre de vulnerabilidades; se documenta para reproducibilidad. Revisar parches y advisories actuales del proveedor antes de instalar o usar en un entorno real.

En un entorno propio aislado, desde esta carpeta, si la dependencia no está disponible, crea un entorno virtual e instala tras revisar la versión y el origen de paquetes. No se ejecutó la instalación durante esta validación porque estaba disponible. Evita instalaciones globales y no exportes secretos al venv. En un laboratorio sin red, aprovisiona la dependencia por canal de paquetes confiable previamente.

```bash
python3 -m venv .venv
# Linux/macOS:
. .venv/bin/activate
python -m pip install -r requirements.txt
python -B -c "import cryptography; print(cryptography.__version__)"
```

Windows usa el intérprete del venv (p. ej., `.venv\Scripts\python.exe`) en lugar de activar si la política bloquea scripts. No modificar políticas de PowerShell. Windows/macOS no se probaron. OpenSSL CLI es opcional para el anexo E; no sustituye AEAD de biblioteca.

## Laboratorios y código

Todos son locales, en memoria y datos ficticios; sin servicios ni conexiones externas. Las trazas reproducen valores públicos del algoritmo o vectores normativos. Los mecanismos estándar (AEAD, RSA-OAEP, X25519, KDF, AES-KW) se delegan a biblioteca y crean claves efímeras no persistidas. Nunca emplear en producción los modelos de sobre, nonce, idempotencia, framing o contraseña de aula sin revisión de arquitectura y protocolo.

| Laboratorio | Programa |
|---|---|
| [10-A — SHA-256](laboratorios/10A-sha.md) | [sha_traza.py](codigo/sha_traza.py) |
| [10-B — Manifiestos](laboratorios/10B-integridad.md) | [integridad.py](codigo/integridad.py) |
| [10-C — HMAC y replay](laboratorios/10C-hmac.md) | [mac.py](codigo/mac.py) |
| [10-D — AES](laboratorios/10D-aes.md) | [aes_ronda.py](codigo/aes_ronda.py) |
| [10-E — Modos](laboratorios/10E-modos.md) | [modos.py](codigo/modos.py) |
| [10-F — GHASH](laboratorios/10F-ghash.md) | [gcm_campo.py](codigo/gcm_campo.py) |
| [10-G — ARX y Poly1305](laboratorios/10G-chacha.md) | [chacha_traza.py](codigo/chacha_traza.py) |
| [10-H — AEAD](laboratorios/10H-aead.md) | [aead.py](codigo/aead.py) |
| [10-I — Nonces](laboratorios/10I-nonce.md) | [nonce.py](codigo/nonce.py) |
| [10-J — HKDF](laboratorios/10J-hkdf.md) | [kdf.py](codigo/kdf.py) |
| [10-K — Contraseñas](laboratorios/10K-passwords.md) | [passwords.py](codigo/passwords.py) |
| [10-L — RSA híbrido](laboratorios/10L-rsa.md) | [hibrido_rsa.py](codigo/hibrido_rsa.py) |
| [10-M — X25519](laboratorios/10M-ecdh.md) | [intercambio.py](codigo/intercambio.py) |
| [10-N — Sobre y rewrap](laboratorios/10N-envelope.md) | [envelope.py](codigo/envelope.py) |
| [10-O — SHA3 y representación](laboratorios/10O-representacion.md) | [representacion.py](codigo/representacion.py) |
| [10-P — Presupuesto SaaS](laboratorios/10P-presupuesto.md) | [presupuesto.py](codigo/presupuesto.py) |

Ejecuta desde esta carpeta (con Python del entorno que tiene dependencia):

```bash
python3 -B codigo/sha_traza.py
python3 -B codigo/representacion.py
python3 -B codigo/integridad.py
python3 -B codigo/mac.py
python3 -B codigo/aes_ronda.py
python3 -B codigo/modos.py
python3 -B codigo/gcm_campo.py
python3 -B codigo/chacha_traza.py
python3 -B codigo/aead.py
python3 -B codigo/nonce.py
python3 -B codigo/kdf.py
python3 -B codigo/passwords.py
python3 -B codigo/hibrido_rsa.py
python3 -B codigo/intercambio.py
python3 -B codigo/envelope.py
python3 -B codigo/presupuesto.py
python3 -B -m unittest discover -s tests -v
```

Para los bloques Python de laboratorio inicia `PYTHONPATH=codigo python3 -B` en Linux/macOS y pega el bloque; alternativamente redirige un archivo de aula al intérprete. La suite realiza 148 pruebas, incluidas muchas negativas y vectores públicos; no implica certificación de seguridad. No ejecutar pruebas con datos de negocio. 

## Anexos

330 ejemplos de expresión y comandos distribuidos en cinco catálogos; además 17 recetas.

- [A — Hash, representación y MAC](anexos/A-hashes.md): 73 expresiones.
- [B — AES, modos, campos y ChaCha](anexos/B-bloques-campos.md): 64 expresiones.
- [C — AEAD, nonces, claves y capacidad](anexos/C-aead-claves.md): 60 expresiones.
- [D — Derivación, contraseñas y asimetría](anexos/D-kdf-asimetrica.md): 59 expresiones.
- [E — Comandos Python/OpenSSL](anexos/E-comandos.md): 74 comandos, 69 ejecutados, 5 equivalencias no ejecutadas.
- [F — Recetas de diagnóstico](anexos/F-recetas.md): 17.

## Evaluación y calidad

[Evaluación (100 puntos)](evaluacion.md) · [Soluciones y rúbrica](soluciones.md) · [Glosario](glosario.md) · [Registro de pruebas](registro-pruebas.md) · [Referencias R130–R150](../../docs/referencias.md).

Las 16 lecciones profundizan en los mecanismos, interpretación y aplicación profesional: ejemplos numéricos, derivaciones, vectores intermedios y controles de diseño. Ejecutados 16 programas, bloques de 16 laboratorios, 148 pruebas, 256 expresiones y 69 comandos. No se probó despliegue, KMS, RLS, sistema distribuido, redes, certificación FIPS ni canales laterales; el material no reemplaza bibliotecas/protocolos reconocidos ni revisión de seguridad. Próximo: [módulo 11 — PKI, certificados digitales y TLS](../11-pki-tls/README.md).
