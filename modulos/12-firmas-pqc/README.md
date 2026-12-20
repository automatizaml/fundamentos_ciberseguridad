# Módulo 12 — Firmas digitales/electrónicas y criptografía postcuántica

[Curso](../../README.md) · [Programa](../../docs/programa.md) · [Módulo anterior](../11-pki-tls/README.md)

**Parte III: Criptografía · Nivel avanzado · 75–100 horas orientativas (no pilotadas).**

Este módulo culmina la parte de criptografía y vincula matemáticas, bytes, formatos de firma, confianza, evidencia probatoria y transformación de un servicio documental. No confunde una firma criptográficamente válida con identidad acreditada, consentimiento probado, conformidad normativa o preservación de largo plazo.

## Competencias medibles

- Interpretar EMSA-PSS, ECDSA y Ed25519, sus representaciones y parámetros; verificar firmas positivas y negativas.
- Delimitar bytes firmados, atributos CMS/ESS, certificados, JWS y revisiones PDF; distinguir datos autenticados de datos meramente adjuntos.
- Construir solicitudes y respuestas RFC 3161 en una TSA de aula; distinguir tiempo declarado, tiempo corroborado y validación histórica.
- Diseñar un flujo documental multitenant con autorización, consentimiento, control de concurrencia, idempotencia, exportación y conservación.
- Separar el problema legal chileno del mecanismo criptográfico y documentar evidencia faltante sin declarar conformidad.
- Explicar los principios matemáticos de ML-KEM, ML-DSA y SLH-DSA y practicar operaciones reales con OpenSSL.
- Elaborar un inventario y plan de criptoagilidad con presupuestos medibles de tamaño, interoperabilidad, dependencia y conservación.

## 20 lecciones

- [01. De la criptografía a la evidencia: qué significa firmar](01-propiedades.md)
- [02. RSA-PSS: exponenciación modular, codificación EMSA y parámetros](02-rsa-pss.md)
- [03. ECDSA: puntos, orden de grupo, dos escalares y representación de firma](03-ecdsa.md)
- [04. EdDSA, Ed25519 y separación de variantes](04-eddsa.md)
- [05. Bytes, normalización, canonización y dominios de firma](05-canonizacion.md)
- [06. JWS, firmas de mensajes y control de algoritmos](06-jws.md)
- [07. Certificados de firma digital y vínculo de identidad](07-pki-firmantes.md)
- [08. CMS SignedData, atributos firmados y vinculación de certificado (CAdES)](08-cms-cades.md)
- [09. PDF firmado: revisión binaria, ByteRange, /Contents y validación estructural](09-pdf.md)
- [10. PAdES, revisiones incrementales, cofirmas y niveles B-B/B-T/B-LT/B-LTA](10-pades.md)
- [11. RFC 3161: autoridad de sellado de tiempo, solicitud, respuesta y verificación](11-sellado-tiempo.md)
- [12. Validación histórica, revocación, evidencia y conservación a largo plazo](12-validacion-historica.md)
- [13. Firma electrónica en Chile: Ley 19.799, firma simple/avanzada, fechado y documentos laborales](13-chile.md)
- [14. Evidencia de consentimiento, autorización y transacciones de firma en SaaS](14-flujo-documental.md)
- [15. Auditoría resistente a alteración: manifiestos, Merkle y exportación](15-auditoria-archivo.md)
- [16. Computación cuántica y riesgo postcuántico: qué cambia y qué no](16-riesgo-cuantico.md)
- [17. Retículos, módulos polinómicos y ML-KEM: establecimiento de claves postcuántico](17-ml-kem.md)
- [18. ML-DSA: firma basada en módulos de retículos](18-ml-dsa.md)
- [19. SLH-DSA: firmas hash-based sin estado y árboles de autenticación](19-slh-dsa.md)
- [20. Criptoagilidad, integración de firma y transición postcuántica](20-migracion.md)

## 22 laboratorios

- [Laboratorio A — Tres familias de firma](laboratorios/A-firmas.md)
- [Laboratorio B — Codificación EMSA-PSS](laboratorios/B-pss.md)
- [Laboratorio C — DER y r||s](laboratorios/C-ecdsa.md)
- [Laboratorio D — Ed25519, vector RFC 8032](laboratorios/D-edwards.md)
- [Laboratorio E — Representación canónica y contexto](laboratorios/E-canon.md)
- [Laboratorio F — JWS compacto con política Ed25519](laboratorios/F-jws.md)
- [Laboratorio G — Certificados firmante y TSA](laboratorios/G-pki.md)
- [Laboratorio H — CMS attached y detached](laboratorios/H-cms.md)
- [Laboratorio I — ESS y vinculación del certificado](laboratorios/I-cades.md)
- [Laboratorio J — PDF real y ByteRange](laboratorios/J-pdf.md)
- [Laboratorio K — Sello de tiempo RFC 3161 local](laboratorios/K-timestamp.md)
- [Laboratorio L — Manifiesto y sello de servicio](laboratorios/L-evidencia.md)
- [Laboratorio M — Control de estado e idempotencia](laboratorios/M-flujo.md)
- [Laboratorio N — Estado histórico y política](laboratorios/N-validacion.md)
- [Laboratorio O — Prueba de inclusión y checkpoint](laboratorios/O-merkle.md)
- [Laboratorio P — Paquete y manifiesto de preservación](laboratorios/P-archivo.md)
- [Laboratorio Q — Anillo negacíclico y compresión](laboratorios/Q-reticulo.md)
- [Laboratorio R — ML-KEM real y rechazo implícito](laboratorios/R-kem.md)
- [Laboratorio S — ML-DSA y SLH-DSA reales](laboratorios/S-pq-firma.md)
- [Laboratorio T — Firma dual y política AND](laboratorios/T-hibrido.md)
- [Laboratorio U — Presupuesto y priorización PQ](laboratorios/U-migracion.md)
- [Laboratorio V — OpenSSL: comandos de firma, certificado, CMS y TSP](laboratorios/V-cli.md)

## Preparación

Entorno de referencia: Linux x86_64, Python 3.12.16, cryptography 50.0.0, OpenSSL CLI 3.5.10 (proveedor predeterminado) y Poppler pdfsig 25.03.0 opcional. La biblioteca criptográfica y el ejecutable OpenSSL no necesariamente usan la misma versión de OpenSSL. No instalar raíces de prueba en el sistema. Usa una VM propia aislada y una carpeta desechable; no emplees documentos, claves, certificados, cuentas ni tenants reales.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
openssl version
python3 -B -m unittest discover -s tests -v
```

La instalación es preparación opcional con índice autorizado; no fue necesaria en el entorno de referencia. OpenSSL 3.5 o superior debe ofrecer los algoritmos PQ requeridos (la versión por sí sola no garantiza disponibilidad). Windows y macOS no se probaron. Python puro cubre los modelos; no sustituye bibliotecas criptográficas revisadas. Los scripts se ejecutan desde aquí, por ejemplo `python3 -B codigo/pdf_firma.py`. En las expresiones usa `PYTHONPATH=codigo python3 -B`. Las claves de aula son efímeras, algunas se serializan solo dentro de temporales privados; no hay garantía de borrado forense ni zeroization.

## Anexos de consulta

- [A — Firmas clásicas, formatos, canonización y JWS](anexos/A-firmas-formatos.md): 101 expresiones.
- [B — PKI, CMS, PDF y sellado de tiempo](anexos/B-pki-cms-pdf.md): 71 expresiones.
- [C — Evidencia, workflow y archivo](anexos/C-evidencia-archivo.md): 70 expresiones.
- [D — Criptografía postcuántica](anexos/D-postcuantica.md): 115 expresiones.
- [E — Comandos Python, OpenSSL y PDFsig](anexos/E-comandos.md): 98 comandos ejecutados y tabla adicional de sintaxis.
- [F — Recetas de diagnóstico](anexos/F-recetas.md): 24 recetas.

## Evaluación y evidencia

[Evaluación](evaluacion.md) · [Soluciones y rúbrica](soluciones.md) · [Glosario](glosario.md) · [Registro de pruebas](registro-pruebas.md) · [Referencias R169–R191](../../docs/referencias.md).

Las prácticas incluyen firmas reales clásicas y postcuánticas, CMS/ESS, dos perfiles de una PDF mínima, RFC 3161 local y comprobaciones negativas. No demuestran conformidad PAdES integral, certificación FIPS, identidad de personas, firma electrónica avanzada chilena, fechado acreditado ni un sistema productivo. Los modelos de workflow, validación histórica, archivo y firma dual tienen un alcance didáctico estricto; no constituyen estándares de firma híbrida.

**Siguiente unidad:** [módulo 13 — Metodologías de evaluación de seguridad autorizada](../13-evaluacion-autorizada/README.md) (parte IV).
