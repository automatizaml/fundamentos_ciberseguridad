# 32. SBOM: SPDX, CycloneDX, purl, grafo y comparación

[Índice](README.md) · [Anterior](31-registry.md) · [Siguiente](33-scanner.md)

**Objetivo observable:** explicar el mecanismo y sus límites; distingue bom-ref, version y aristas; calcula delta de componentes.

Una Software Bill of Materials inventaría componentes de un artefacto y sus relaciones, con formato estructurado. SPDX y CycloneDX ofrecen esquemas/versiones con ámbitos que incluyen licencias, dependencias y otros metadatos. Usar formato estándar facilita intercambio, no garantiza completitud ni exactitud. Identificar componente por nombre solo es ambiguo entre ecosistemas; un Package URL (purl) codifica tipo/namespace/nombre/versión y qualifiers relevantes. CPE puede servir para algunas correlaciones de vulnerabilidad, pero los identificadores no son intercambiables automáticamente; un paquete distro con backport exige fuente de avisos de distro.

La SBOM debe asociarse a digest y plataforma exactos, fuente, generador/versión, fecha y método. Generar desde archivo lock refleja dependencias declaradas/resueltas, mientras escanear rootfs final identifica material detectado instalado; ambos pueden omitir componentes vendorizados, estáticos, dinámicos o metadatos eliminados. Un binario C scratch estático puede incluir código de libc aunque no tenga DB de paquetes. "Cero paquetes encontrados" no equivale a cero dependencias ni vulnerabilidades. Generar inventario de build y runtime ayuda a rastrear toolchain y dependencias transitorias. Define cobertura y limitación.

~~~text
api v2 -> lib-http v1
      -> json-parser v1
SBOM anterior: api v1 -> lib-http v1
delta: api cambiado; json-parser nuevo; nada quitado
~~~

El script usa bom-ref como identidad declarativa para lista de fixtures y aristas; valida unicidad, versiones y referencias a nodos presentes; calcula delta de versiones. No genera archivo validado contra esquema ni resuelve dependencias reales. En producción la comparación debe preservar path/alcance/transitividad y versiones múltiples, además de identidad correcta. Dos componentes con versiones distintas podrían coexistir; un solo mapa por identidad no representa esto sin IDs distintos. Evalúa licencias con fuentes y política autorizada; no deduzcas incumplimiento por nombre de licencia. Usa la SBOM en aprobación, incident response y mantenimiento, no sólo como artefacto decorativo.

## Consolidación práctica

Realiza el [laboratorio 24](laboratorios/24-sbom.md) con [código original](codigo/sbom.py). Componente sin versión, duplicado o arista sin nodo se rechaza. No atribuir cobertura real. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R573, R574, R575, en [referencias](../../docs/referencias.md).
