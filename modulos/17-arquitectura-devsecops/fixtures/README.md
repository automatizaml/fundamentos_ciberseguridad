# Instantáneas de aula

Estos archivos son exportaciones legibles de los modelos usados en código, no configuraciones desplegables ni inventarios reales. No son insumos de red ni de una instalación de paquetes. La suite verifica su correspondencia; el programa integrador usa sus propios modelos, y no toma destinos externos. Cambiar un archivo de instantánea no modifica automáticamente el código. Los nombres de imágenes, hashes/referencias de dependencias y avisos LAB son ficticios; el digest del ZIP y de su manifiesto de fuentes sí se midieron sobre bytes generados en memoria.

- arquitectura.json: nodos y flujos de dfd.py.
- amenazas.csv: hipótesis STRIDE de stride.py.
- config_declarativa.json: modelo config.py; NO YAML Compose.
- plan_ci.json: plan cicd.py; NO workflow de GitHub Actions.
- lock_avisos.json: composición y avisos sintéticos, sin feeds.
- referencia_build.json: declaración y tamaño del ZIP en CPython 3.12.16; sin firma ni nivel SLSA.
