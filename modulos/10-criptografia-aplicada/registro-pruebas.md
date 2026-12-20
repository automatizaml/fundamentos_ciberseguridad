# Registro de validación — Módulo 10

[Índice](README.md)

**Fecha:** 20-12-2026. Linux x86_64, Python 3.12.16, cryptography 50.0.0, OpenSSL backend de cryptography 4.0.1 (9-06-2026), ssl Python y CLI OpenSSL 3.5.10 (1-12-2026). Biblioteca ya instalada, no se probó pip install. Pinned version para reproducibilidad, no afirmación de últimas correcciones de seguridad. No se pilotó dedicación.

## Suite reproducible

```bash
python3 -B -m unittest discover -s tests -v
```

**148 tests — OK.** Todos ejecutados en la plataforma anterior. Los bucles internos cubren múltiples casos, no se cuentan como tests separados.

| Clase | Casos | Evidencia destacada |
|---|---:|---|
| Hash | 8 | Vector abc, longitudes 0…55, padding, rechazo 56 |
| Representation | 7 | SHA3, SHAKE, Unicode, Base64 canónica y límites |
| Integrity | 10 | Incremental, cambio/supresión/adición, tamaño, IDs |
| Mac | 14 | RFC4231, distintos tamaños clave, framing, replay, tiempo y tenant |
| AES | 12 | GF, permutación S-box, ronda y key schedule |
| Modes | 7 | Igualdad ECB/CBC/CTR y padding |
| GHASH | 8 | Campo, vector GCM, contraste AESGCM |
| ChaCha | 4 | Quarter-round y vector Poly1305 |
| AEAD | 14 | Dos algoritmos, tag, nonce, clave, tenant/doc, tamaño y replay |
| Nonce | 7 | Contador simbólico, límite, snapshot, aproximación |
| KDF | 9 | RFC 5869, longitudes 1…8160, contexto, límites |
| Password | 12 | Argon2id, rechazo, upgrade, PBKDF2 y scrypt |
| RSA | 8 | OAEP+AEAD, capacidad, privada/tenant/wrap incorrectos |
| Exchange | 6 | X25519, transcript, nulo, acuerdo |
| Envelope | 15 | Rewrap, AAD, wrap, retirada prematura |
| Capacity | 7 | Presupuestos de tamaño/memoria y llamadas |
| **Total** | **148** | **Aprobados** |

Adicionalmente se ejecutaron 16 programas individualmente; se extrajeron y ejecutaron los 16 bloques Python de los laboratorios desde la raíz del módulo con PYTHONPATH apuntando a codigo; todos finalizaron con éxito. Se ejecutaron ejemplos Python embebidos en la teoría; el de SHAKE se contrastó con biblioteca y se corrigió su cadena esperada en revisión. Se evaluaron las 256 expresiones de A–D al redactar, resultados de dominio y metadatos/booleanos incluidos. E contiene 74 comandos (69 verificados en Linux, cinco equivalencias Windows/macOS solo documentadas). Las selecciones de tests se solapan con suite, no se contabilizan de nuevo. F contiene 17 recetas.

## Límites

Los modelos de SHA de un bloque, AES de primera ronda, GHASH, quarter-round/Poly1305, framing, contador y sobre son didácticos. No se certifica operación en tiempo constante; no implementar primitivas propias en producción. Las demostraciones de AEAD, RSA-OAEP, X25519, KDF y AES-KW delegan en biblioteca, generan material efímero en memoria y no imprimen claves privadas, DEK, KEK o verificadores de contraseña. Los valores de vector reproducibles explícitamente públicos pueden mostrarse. La memoria de Python no ofrece garantía de borrado seguro. No redes, persistencia, bases, servicios, KMS/HSM ni TLS reales. No se probó resistencia ante fallos de infraestructura, condiciones concurrentes, controlador de replay distribuido, pruebas de carga, canal lateral o cumplimiento normativo. No se verificó visualmente cada fórmula renderizada en GitHub. Las recomendaciones de parámetros necesitan calibración, revisión y vigencia; no extrapolar modelos de capacidad a benchmark. El módulo es material de formación, no sistema listo para uso en producción.
