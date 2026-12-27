# 39 · Manifiesto de fuente, integridad y firma de artefacto

Un manifiesto relaciona path, longitud y SHA-256. app/supply.py recorre lista cerrada de archivos fuente/config/test, no directorios runtime, keys ni DB. Ordena rutas y serializa canónicamente, permitiendo comparar conjunto y contenido. Rechaza symlinks encontrados en archivos permitidos para evitar incluir objeto no esperado. No declara que el manifiesto incluya todo el árbol del repositorio ni demuestra reproducibilidad de binarios.

Ed25519 de cryptography firma bytes del manifiesto con clave efímera generada localmente y verifica con pública. Test modifica valor y comprueba fallo; clave distinta no verifica. No tiene raíz de confianza release, certificado acreditado, custodia persistente ni sello de tiempo. Para release real la clave de firma debe estar en servicio protegido, identity/attestation con política, identidad verificable de builder y asociación commit/digest. No confiar en una clave pública incluida en el propio archivo sin origen independiente.

Distinción:
- Hash: detectar diferencia respecto de referencia confiable.
- Firma: verificar uso de clave vinculada a bytes bajo supuestos criptográficos.
- Provenance: evidencia de proceso de build y fuentes, no solo firma.
- SBOM: inventario componentes; no prueba integridad del build por sí solo.

Ejecutar python3 -m app.supply; la firma efímera no debe publicarse como firma de release ni FEA.
