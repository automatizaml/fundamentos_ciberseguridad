# 38 · Dependencias, SBOM, VEX y contexto de vulnerabilidad

Un inventario de paquetes no es un scanner y un scanner no demuestra explotabilidad. Paquetes directos, transitivos, OS de imagen, runtime y herramientas de build pueden introducir vulnerabilidades. Usar versiones fijadas, lock con hashes, digest base y verificación de procedencia. La lista requirements de aula captura versiones observadas localmente, no es un lock completo ni confirmación de repositorios públicos.

app/supply.py compara paquetes listados con importlib.metadata y construye inventario de observación. No genera formato SPDX/CycloneDX validado, no consulta vulnerabilidades, no detecta componentes OS o recursos binarios. Una versión coincide no significa segura; buscar avisos del proveedor, repositorio de distribución, CVE, contexto/exposición, KEV y VEX según módulo 15. Si un CVE alto afecta biblioteca sólo de test, decisión y evidencia; si afecta frontera de identidad, priorizar y retest. No ignorar simplemente por etiqueta.

Release gate: escaneo autorizado local del artefacto propio, inventario formal, revisión de findings por severidad + contexto y plazo, justificación de excepciones con dueño y vencimiento, digest, attestations. No subir código/secretos a herramientas externas sin autorización. El build candidato no se ejecutó, imágenes tags en vez de digest; la evaluación queda pendiente.
