# 15.08 — Dependencias, SBOM y artefactos efectivos

[Volver al módulo](README.md) · [Laboratorio F](laboratorios/F-sbom.md)

**Objetivos.** Distinguir inventario declarativo, artefacto construido y runtime; reconciliar componentes sin inferir ausencia por datos incompletos.

Una Software Bill of Materials documenta componentes y, según formato y alcance, sus relaciones, versiones, identificadores y metadatos. CycloneDX y SPDX son formatos establecidos; una SBOM no es automáticamente completa, actual, verificable, ni evidencia de que cada componente se ejecute. No se puede deducir el estado de una plataforma por un listado de dependencias de código fuente si los artefactos finales difieren.

### Tres momentos del inventario

| Momento | Ejemplo | Pregunta pendiente |
|---|---|---|
| Resolución de dependencias | Proyecto y lockfile | ¿Cuál paquete se materializó? |
| Build | Artefacto con SBOM y digest | ¿Qué se incluyó realmente? |
| Despliegue/runtime | Revisión efectiva de servicio | ¿Es este el artefacto activo? |

Un lockfile puede fijar dependencias transitivas, marcadores de entorno y hashes; su semántica es de herramienta. Un paquete puede ser dependencia de desarrollo que no llega a producción. Una biblioteca pudo integrarse de forma estática, vendorizada, reempaquetada o copiada manualmente; herramientas de inventario tienen límites de visibilidad. Una dependencia directiva puede resolver transitivamente otra biblioteca. El identificador de paquete (purl) distingue tipo/ecosistema, nombre, versión y otros atributos; no es un certificado ni un sustituto de integridad. CPE se orienta a identificación de plataformas; la relación entre ambos requiere evidencia y mapeo explícito, no conversión por similitud textual.

Un digest de imagen OCI fija contenido direccionado por hash según tipo de descriptor: manifest, índice multiarch, configuración, capas. No confundir ID de imagen del motor con digest de descriptor remoto, y no confundir digest de índice con manifest de arquitectura desplegada. Una etiqueta mutable no fija contenido. Registrar digest y procedencia (firma o attestación si aplica) por separado: la coincidencia de hash prueba igualdad respecto de referencia esperada, no que su contenido sea seguro.

## Reconciliación

Nuestro fixture declara build B1 con lib-a 1.0.0 y lib-b 2.0.0. Un conjunto runtime parcial B1 describe lib-a 1.1.0 y digest distinto; no informa lib-b. El resultado distingue discrepancia de versión/digest y ausencia indeterminada. Si el inventario B2 fuese de un artefacto distinto, no son comparables como medición de un mismo build. No inventar correspondencia por versión. Un inventario que solo observa runtime no prueba que componentes declarados no estén presentes.

El [programa](codigo/sbom.py) compara referencias únicas por build; devuelve campos distintos y metadatos faltantes. No valida un SBOM CycloneDX/SPDX ni hashes reales. `hashA` es un identificador simbólico, no SHA. Ausencia observada con cobertura completa no demuestra que código está ausente en todas las rutas: define la cobertura.

Para estudiar aplicación a tu SaaS, piensa en la cadena imagen base→bibliotecas de sistema→dependencias Python→API→cliente JS→servicios de datos. Son ámbitos distintos. No agrupar dos imágenes por tener el mismo tag. Un servicio de datos administrado por terceros requiere evidencia del proveedor, no inventario de paquetes del host. Una dependencia de build no debe descartarse automáticamente: plantea impacto sobre cadena de suministro, aunque la ejecución del servicio no la cargue.

Ejercicio: diseña una plantilla que tenga identificador de componente, ecosistema, versión, hash/build, alcance de la observación, fuente, fecha de corte y nivel de completitud. Ejecuta F y analiza por qué no se puede considerar ausente lib-b. Referencias R238–R239.
