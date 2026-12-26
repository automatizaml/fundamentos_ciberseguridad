# 10. Integridad criptográfica: hash, manifiesto y anclaje

[Índice](README.md) · [Código relacionado](codigo/huella.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

SHA-256 transforma mensaje arbitrario en digest de 256 bits. Hay tres conceptos: preimage, second preimage y colisión. Para integridad se compara digest y longitud de una copia con referencia confiable. Cambiar un byte cambia digest con probabilidad abrumadora; no usar hash como prueba de autoría o instante. Si alguien puede sustituir archivo y manifiesto simultáneamente, coincidencia no detecta. Por eso preservar manifiesto, referencia, firma o MAC, autoridad y control de acceso. HMAC usa secreto compartido, autentica a quien conoce clave, no no repudio; en ejemplo clave ficticia no utilizable, nunca almacenar real en repo.

Manifest de aula: nombre lógico→size y sha256; verificación muestra missing, extra, changed. Orden canónico JSON (sort_keys, separators, UTF-8) determina representación para MAC; no equivale a estándar de canonicalización interoperable, no firmar JSON ambiguo con float sin contrato. El conjunto exacto importa: verificar un archivo sin lista de esperados no detecta omisión. Hash de TAR/ZIP no es hash de archivos internos. Comparar ambos niveles cuando corresponde.

Ejemplo dos documentos a,b; copia a modificada, b ausente y c extra. Reportar tres tipos, no "falló hash". En evidencia, sellar digest del original y copia, versión herramienta y fecha y conservar referencia fuera del alcance de quien procesa. Si prueba negativa detecta modificación, no intentar reparar original: nueva adquisición autorizada o investigación de divergencia. No utilizar MD5 solo como mecanismo de integridad ante adversario. Los digest de fixtures son originales y reproducibles.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con huella.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
- R845 — [Python 3.12 hashlib](https://docs.python.org/3.12/library/hashlib.html). Hashes SHA-256.
