# 14. Software, paquetes, imágenes y SBOM

## Objetivos

Distinguir inventario de software, inventario de artefactos y SBOM; comprender versiones, digest, dependencia directa/transitiva y cobertura. Preparar aplicabilidad de CVE sin consultar ni explotar vulnerabilidades.

## 1. Identidades de software

Nombre de librería no identifica por sí solo componente: ecosistema, proveedor, nombre, versión, arquitectura, distribución/build, origen, alcance y artefacto. Dos ecosistemas pueden compartir nombre. Un paquete instalado puede no cargarse, una dependencia transitive puede existir en entorno pero no aparecer en manifest directo. Una biblioteca embebida podría no figurar en gestor de paquetes. Se debe distinguir software presente, desplegado, ejecutado y autorizado. Un inventario de código no equivale inventario de runtime; fuentes por capa.

En contenedores, tag (por ejemplo app:1.0) puede apuntar a otro contenido; digest de imagen identifica un objeto de contenido según formato y plataforma. Un manifiesto multiarch puede referir distintos manifests: registrar digest del índice y de artefacto efectivo cuando corresponda. Digest no prueba calidad, firma, procedencia ni ausencia de vulnerabilidades. Una referencia explícita con sha256 no prueba que se obtuvo ese contenido; verificar enlace y evidencia. SBOM ligado a un digest/build tiene más valor que lista sin versión.

## 2. SBOM: Software Bill of Materials

Formatos como CycloneDX y SPDX describen componentes y relaciones mediante esquemas versionados; no son simples CSV de nombres. Una SBOM puede incluir identificadores (purl, CPE, bom-ref), versiones, hashes, proveedor, dependencias, licencias, alcance y metadatos. Cada formato define cómo representar lo conocido/desconocido y relaciones. No inventar purl ni CPE al asociar un paquete; nombre/versión ambiguos pueden generar errores de aplicabilidad. Campo ausente se trata como incertidumbre.

Para el curso, [software.py](codigo/software.py) usa una lista mínima de Componente(ref,ecosistema,nombre,version,directo) y aristas de dependencia. Valida unicidad y referencias existentes, cuenta versión conocida y faltantes. No genera SBOM estándar, no parsea archivos de terceros, no valida licencias o firma ni cruza CVE. referencia_imagen distingue un patrón de digest explícito restringido de etiqueta; no interpreta todas las sintaxis OCI. Una arista indica dependencia declarada, no prueba llamada de runtime.

| ref | ecosistema | nombre | versión | alcance |
|---|---|---|---|---|
| C1 | pypi | app-ficticia | 1.0 | directa |
| C2 | pypi | lib-ficticia | desconocida | transitiva |

El resultado es 2 componentes, 1 versión conocida, 1 sin versión, 1 dependencia. Cobertura de versión 50% entre componentes conocidos no significa 50% del software real inventariado; puede faltar otro componente. Si SBOM incompleta, no asumir que paquete no listado está ausente.

## 3. Aplicabilidad posterior

Ante un anuncio de vulnerabilidad, se necesita producto/ecosistema/version exactos, fuente autorizada, contexto de build y evidencia de aplicabilidad. Distribuciones pueden incorporar backports sin que versión upstream aparente cambie; usar avisos y versión de paquete de distribución. No unir por nombre superficial. Un componente presente no implica que la condición vulnerable sea alcanzable, pero tampoco ausencia de riesgo sin evaluación. El módulo 15 trabajará CVE/CWE/CVSS/EPSS de forma separada de inventario.

Mantener hardware, firmware, SO, paquetes, runtime, imagen, dependencias y prácticas de actualización en CMDB; owner y support lifecycle (fecha fuente) permiten planificar parches y retirar software no autorizado. No ejecutar instalación, escaneo de versiones de servicios externos ni consultas de vulnerabilidades en este módulo.

## 4. Metadatos y privacidad

SBOM real puede revelar arquitectura y dependencias privadas; preservar acceso y clasificación. No exportar manifiestos de producción a repositorio público. Crear durante pipeline autorizado y relacionar artefacto exacto (módulo 22), verificar esquema y cobertura. No instalar demonios o paquetes por ejecutar ejercicio. Se usan nombres ficticios: no corresponden a librerías reales o versiones vulnerables. No asumir que un import en Python demuestra componentes transitivos completos; el proceso requiere fuentes complementarias.

**Práctica:** [Laboratorio M](laboratorios/M-software.md). Rechaza arista ajena, distingue etiqueta y digest de aula. Diseña ficha SBOM con [plantilla](plantillas/05-software.csv). **Fuentes:** R207–R208, R224. [Siguiente](15-dependencias.md).
