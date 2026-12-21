# E — Referencia de plataforma y herramientas (no ejecutadas)

[Volver al módulo](../README.md)

Estas referencias son exclusivamente sobre un recurso **preidentificado, aislado y propio**, con autorización y evidencia minimizada. Los nombres LAB15_APP_FIXTURE y python3-lab-fixture son marcadores de un laboratorio hipotético, no se proporcionan instalaciones ni se han ejecutado las consultas. No se instala software ni se consulta el inventario de servidores reales. Para versiones, revisar el aviso de proveedor de la release aplicable. No enviar datos de infraestructura a herramientas externas sin autorización.

| Consulta o herramienta | Propósito | Límite |
|---|---|---|
| `dpkg-query --show --showformat='${Package}\t${Version}\t${Architecture}\n' python3-lab-fixture` | Versión de paquete específico hipotético | No es runtime ni estado de parche |
| `apt-cache policy python3-lab-fixture` | Estado instalado/candidato en caché de APT | No actualiza índices ni acredita repos |
| `rpm -q --queryformat '%{NAME} %{EPOCH}:%{VERSION}-%{RELEASE}.%{ARCH}\n' lab-fixture` | Identidad de paquete RPM hipotético | No aplica orden SemVer |
| `docker container inspect --format '{{.Image}}' LAB15_APP_FIXTURE` | ID de imagen de contenedor preidentificado | No equivale a manifest digest remoto |
| `docker container inspect --format '{{.State.StartedAt}}' LAB15_APP_FIXTURE` | Inicio del contenedor | No prueba composición |
| `docker image inspect --format '{{json .RepoDigests}}' LAB15_IMAGE_FIXTURE` | Referencias de digest asociadas a imagen de aula | No certifica provenance |
| `python3 -m pip show lab-fixture` | Metadata de un paquete ficticio en entorno aislado | No garantiza import efectivo |
| `python3 -m pip check` | Consistencia de dependencias en entorno de aula aislado | No es prueba de ausencia de vulnerabilidad |
| `SHOW server_version;` | Versión PostgreSQL de sesión de laboratorio ya establecida | No inventario de extensiones ni estado efectivo de parche |
| `SHOW server_version_num;` | Representación numérica compatible según PostgreSQL | No comparador de otros productos |
| `Get-ItemPropertyValue -Path 'HKLM:\SOFTWARE\LAB15_FIXTURE' -Name 'Version'` | Leer metadata ficticia específica en VM Windows de aula, si existe | No estado runtime ni Windows Update |
| [Calculador FIRST 3.1](https://www.first.org/cvss/calculator/3.1) | Comparación de vector sintético | No se ejecutó la UI |
| [Calculador FIRST 4.0](https://www.first.org/cvss/calculator/4.0) | Cálculo oficial de score sobre vector de aula | El parser local no calcula score 4.0 |
| [Debian Security Tracker](https://security-tracker.debian.org/tracker/) | Interpretar avisos por distribución | No descargar ni buscar un activo real desde el laboratorio |
| [Ubuntu Security Notices](https://ubuntu.com/security/notices) | Ver fuente de revisión de paquete | No equivale a patch activo |
| [CVE JSON Schema](https://github.com/CVEProject/cve-schema) | Consultar contrato de datos | El modelo de aula no valida esquema |
| [OSV Schema](https://ossf.github.io/osv-schema/) | Consultar rangos y aliases | No ejecutamos API o scanner |
| [CycloneDX](https://cyclonedx.org/specification/overview/) | Representación SBOM | Modelo no genera documento conforme |
| [FIRST EPSS](https://www.first.org/epss/) | Entender snapshot y valores | No se consultan puntuaciones reales |
| [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) | Entender catálogo y procedencia | No se consultaron entradas ni se inventan señales |

No usar comandos de actualización, reinicio, escaneo, explotación, captura ni descarga automatizada como parte del módulo. Docker, PostgreSQL, Windows, RPM y herramientas externas no se probaron; dpkg solo se ejecutó como comparador de cadenas en el anexo D. Si se requiere documentación del host real, coordinar flujo de administración autorizado fuera del aula.
