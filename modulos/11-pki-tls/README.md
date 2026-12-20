# Módulo 11 — PKI, certificados digitales y TLS

[Curso](../../README.md) · [Programa](../../docs/programa.md) · [Módulo anterior](../10-criptografia-aplicada/README.md)

**Parte III: Criptografía · Nivel técnico avanzado · Duración orientativa: 55–70 horas (no pilotada).**

El propósito no es aprender a instalar un certificado únicamente: comprender la cadena de confianza, campos X.509, decisiones del verificador, mecanismos internos de TLS 1.3, automatización y su aplicación a infraestructura SaaS. Se conserva la pauta de especial profundidad, práctica de código original y comandos con evidencia.

## Competencias

- Construir y validar una jerarquía privada efímera sin instalar confianza del sistema.
- Interpretar DER/PEM, X.509, SAN/AKI/SKI, CSR, restricciones y revocación.
- Reconstruir el intercambio TLS, transcript, derivación HKDF, AEAD y framing.
- Separar TLS, SNI, ALPN, identidad, mTLS y autorización por tenant.
- Diseñar automatización ACME, inventario, rotación, diagnóstico y arquitectura SaaS con controles por enlace.

## 16 lecciones (más de 13.000 palabras de teoría)

- [11.1 — PKI: de la criptografía asimétrica a una identidad verificable](01-confianza.md)
- [11.2 — ASN.1, DER, PEM, PKCS y estructura binaria de certificados](02-asn1-der.md)
- [11.3 — X.509 v3: campos, extensiones y semántica](03-x509.md)
- [11.4 — Solicitud PKCS#10, emisión CA y perfiles de certificación](04-csr-emision.md)
- [05. Construcción y validación de la ruta de confianza](05-validacion-rutas.md)
- [06. Identidad de servicio: SAN, nombres DNS, IP y comodines](06-identidad-nombres.md)
- [07. Revocación: CRL, OCSP, vigencia y decisiones ante fallos](07-revocacion.md)
- [08. Automatización de certificados mediante ACME](08-acme.md)
- [09. TLS por dentro: capas, registros y flujos de bytes](09-tls-registros.md)
- [10. Handshake TLS 1.3: negociación, autenticación y transcript](10-handshake-tls13.md)
- [11. Key schedule de TLS 1.3: HKDF, transcript, claves y nonces](11-key-schedule.md)
- [12. TLS 1.2, reanudación, PSK y riesgo de 0-RTT](12-tls12-reanudacion.md)
- [13. mTLS: autenticación de ambos extremos y autorización](13-mtls.md)
- [14. SNI, ALPN, HTTP y reverse proxy](14-sni-alpn.md)
- [15. Operar certificados y diagnosticar HTTPS sin desactivar seguridad](15-operacion-diagnostico.md)
- [16. Diseño integrado para SaaS: confianza por enlace, identidad y operación](16-arquitectura-saas.md)

## Laboratorios (16)

- [Laboratorio A — Jerarquía X.509](laboratorios/A-pki.md)
- [Laboratorio B — DER y TLV](laboratorios/B-der.md)
- [Laboratorio C — CSR y política de emisión](laboratorios/C-csr.md)
- [Laboratorio D — Validación de rutas y propósito](laboratorios/D-cadena.md)
- [Laboratorio E — SAN DNS/IP y comodines](laboratorios/E-nombres.md)
- [Laboratorio F — CRL y OCSP firmados](laboratorios/F-revocacion.md)
- [Laboratorio G — Framing TLS en memoria](laboratorios/G-registros.md)
- [Laboratorio H — ClientHello propio](laboratorios/H-clienthello.md)
- [Laboratorio I — Vector público del key schedule](laboratorios/I-hkdf.md)
- [Laboratorio J — Handshake TLS real en MemoryBIO](laboratorios/J-tls.md)
- [Laboratorio K — mTLS y decisión por tenant](laboratorios/K-mtls.md)
- [Laboratorio L — SNI y ALPN](laboratorios/L-sni-alpn.md)
- [Laboratorio M — Máquina de estados ACME](laboratorios/M-acme.md)
- [Laboratorio N — Inventario y coincidencia de clave](laboratorios/N-inventario.md)
- [Laboratorio O — HTTPS real por loopback](laboratorios/O-https.md)
- [Laboratorio P — OpenSSL: inspección y verificación](laboratorios/P-openssl.md)

## Preparación y reproducibilidad

Python 3.12 en entorno aislado, cryptography 50.0.0 (versión comprobada, no afirmación de última versión), OpenSSL 3.5 y curl para laboratorios O/P. En Linux/macOS, desde esta carpeta, crea un venv propio. La instalación siguiente es preparación opcional: requiere acceso autorizado a tu índice de paquetes, no fue necesaria en entorno de referencia (dependencia ya disponible). No uses sudo. Windows no probado; adaptar en VM.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -B -m unittest discover -s tests -v
```

Para el código de cada laboratorio utiliza PYTHONPATH=codigo python3 -B, o sigue el script autónomo. Los comandos de verificación usan archivos de una PKI nueva en temporal. No instales raíz ni claves en producción, no abras puertos externos. La CA raíz/intermedia conserva privadas en memoria; solo las dos privadas de hoja se exportan temporalmente con permisos 0600 en el entorno POSIX. No hay garantías de borrado forense ni de zeroization de Python. No hay servicios persistentes.

## Anexos: 322 ejemplos y 18 recetas

- [A — X.509, DER, CSR y validación](anexos/A-x509-identidad.md): 110 expresiones.
- [B — Revocación, ACME e inventario](anexos/B-estado-acme.md): 66 expresiones.
- [C — Registros TLS, HKDF, mTLS y ALPN](anexos/C-tls.md): 72 expresiones.
- [D — Comandos Python, OpenSSL y curl](anexos/D-comandos.md): 74 comandos.
- [E — Recetas de diagnóstico](anexos/E-recetas.md): 18 recetas.

## Evaluación y calidad

[Evaluación (100 puntos)](evaluacion.md) · [Soluciones y rúbrica](soluciones.md) · [Glosario](glosario.md) · [Registro de pruebas](registro-pruebas.md) · [Referencias R151–R168](../../docs/referencias.md).

Comprobadas 127 pruebas, 16 programas Python, 16 bloques de práctica, 248 expresiones y 74 comandos. TLS 1.3 real en MemoryBIO y en servidor propio 127.0.0.1 efímero con Python/curl/OpenSSL (s_client confirma handshake, no HTTP); contraste TLS 1.2 en memoria exclusivamente. No captura, keylog ni secretos de conexiones. ACME es modelo offline; revocación de perfil limitado offline; no se ejecutó Nginx, RLS, CA pública, ECH, OCSP online, reanudación o 0-RTT. La seguridad de producción requiere revisión y pruebas del entorno. No es certificación de conformidad.

**Siguiente unidad:** [módulo 12 — Firmas digitales/electrónicas y criptografía postcuántica](../12-firmas-pqc/README.md).
