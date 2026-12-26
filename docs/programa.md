# Programa del curso

El plan conserva los 32 capítulos del proyecto editorial, adaptados a módulos con lecciones y laboratorios. Los tiempos se ajustarán tras pilotear cada unidad. El grado de profundidad prima sobre una extensión fija en páginas.

| Módulo | Temas | Evidencia práctica prevista |
|---:|---|---|
| [01](../modulos/01-fundamentos/README.md) | Introducción, CIA, activos, amenazas, riesgo, ética, NIST CSF | Inventario y registro de riesgo; evidencia SHA-256 |
| [02](../modulos/02-arquitectura/README.md) | Arquitectura de computadores, CPU, memoria, almacenamiento, privilegios | Representación binaria, CPU y memoria simuladas, persistencia validada y perfil del propio proceso |
| [03](../modulos/03-sistemas-operativos/README.md) | Windows y Linux; kernel, servicios, permisos, identidades, AD DS | Matrices POSIX/DACL, procesos propios, eventos sintéticos, diagnóstico Bash y PowerShell, catálogos de comandos |
| [04](../modulos/04-programacion/README.md) | Python, tipos, regex, CSV/JSON, integridad, sockets locales, Bash, PowerShell, Git y pruebas | Inventario, analizador de eventos/CLI, reportes CSV/JSON, manifiesto, mensajes locales, pruebas y regresión Git |
| [05](../modulos/05-redes/README.md) | OSI y TCP/IP, Ethernet, ARP/ND, IPv4/IPv6, VLAN y encapsulación | Diagrama, cálculo CIDR, modelo de VLAN, PCAP sintético offline y datagrama loopback propio |
| [06](../modulos/06-protocolos/README.md) | TCP, UDP, DNS, DHCP, HTTP/1.1/2/3, TLS y QUIC | Sockets TCP/UDP/HTTP propios, parsers sintéticos, varints, caché DNS, lease DHCP, PCAP de conversación, diagnóstico por etapas |
| [07](../modulos/07-enrutamiento/README.md) | Enrutamiento, NAT, puertos, ICMP, MTU, forwarding, OSPF/BGP y diagnóstico | LPM y RPDB, grafo, NAT y DNAT simbólicos, fragmentación, PCAP sintético de seis tramas, diagnóstico SaaS |
| [08](../modulos/08-controles-red/README.md) | Firewalls, VPN, proxies, WAF, segmentación, Zero Trust e introducción a OT | Motor de reglas y auditoría, estado, AllowedIPs, proxy HTTP propio, cuotas, matriz, autorización por tenant y diagnóstico |
| [09](../modulos/09-matematica-criptografica/README.md) | Bits, aritmética modular, Euclides, primalidad, grupos/campos, probabilidad, entropía, aleatoriedad, colisiones, curvas elípticas y matemática postcuántica | Doce laboratorios: GF(256), Bayes, sesgo, identidades RSA/DH y polinomios públicos de juguete; 125 pruebas y límites explícitos |
| [10](../modulos/10-criptografia-aplicada/README.md) | SHA-2/3, HMAC, AES/modos, GCM, ChaCha20-Poly1305, nonces, HKDF/PBKDF2/scrypt/Argon2id, RSA-OAEP, X25519, DEK/KEK y rotación | 16 laboratorios con trazas matemáticas públicas, mecanismos de biblioteca locales, pruebas negativas, sobre por tenant y presupuesto de recursos; 148 tests |
| [11](../modulos/11-pki-tls/README.md) | PKI, ASN.1/DER, X.509, CSR, rutas, SAN, CRL/OCSP, ACME, TLS 1.3, HKDF, mTLS, SNI y ALPN | 16 laboratorios, jerarquía de certificados, handshake TLS real en memoria y HTTPS loopback, vector público RFC 8448, autorización por tenant, 127 pruebas |
| [12](../modulos/12-firmas-pqc/README.md) | Firmas digitales/electrónicas y criptografía postcuántica | 22 laboratorios, firmas reales clásicas/PQ, PDF/CMS, RFC3161, workflow y evidencia; 197 pruebas |
| [13](../modulos/13-evaluacion-autorizada/README.md) | Metodologías de evaluación autorizada, RoE, NIST/OWASP, muestreo, evidencia, cobertura y retest | 17 laboratorios, evaluación simbólica/offline, HTTP propio efímero y SQLite en memoria, 129 pruebas, ocho plantillas |
| [14](../modulos/14-inventario-exposicion/README.md) | Inventario y exposición de activos autorizados, identidad, direcciones/bind, DNS, Docker, cloud, proxy, certificados, IAM, SBOM, dependencias, deriva y métricas | 17 laboratorios, sockets propios TCP/UDP loopback y modelos offline, 142 pruebas, 8 plantillas |
| [15](../modulos/15-vulnerabilidades/README.md) | Vulnerabilidades, CWE/CVE, comparadores, backport, SBOM, VEX, CVSS 3.1/4.0, EPSS, KEV, SSVC, triage y remediación | 19 laboratorios, 171 pruebas; fórmulas 3.1, cálculo trazable 4.0 con tablas externas, contraste con FIRST, gestión de cartera sintética |
| [16](../modulos/16-validacion-remediacion/README.md) | Validación controlada, oráculos, aislamiento, transacciones, pruebas negativas, evidencia y remediación | 18 laboratorios, 130 pruebas; SQLite en memoria, 12 contratos, rollback, retest con baseline simulado, gate pendiente |
| [17](../modulos/17-arquitectura-devsecops/README.md) | Arquitectura web, DFD/STRIDE, origen, proxy, DTO, tenant, segmentación, SAST/SCA/SBOM, build, procedencia, CI, gate y canary | 21 laboratorios, 175 pruebas; HTTP propio, ZIP reproducible, 5/10 requisitos verificados en modelo, gate pendiente |
| [18](../modulos/18-seguridad-bases-datos/README.md) | SQL parametrizado, multitenancy, roles, RLS, pool, FK, MVCC, transacciones, ORM, HBA/TLS, backup/PITR, RAG/BI y seguridad operacional | 24 laboratorios, 132 pruebas; SQLite real, CAS y restore; 3 scripts PostgreSQL 17 nativos preparados no ejecutados, 10/15 controles locales, gate pendiente |
| 19 | [XSS, CSRF, SSRF, archivos y control de acceso](../modulos/19-seguridad-web/README.md) | Portal documental, navegador, API ASGI, pruebas negativas de objeto, egreso y archivos sintéticos |
| 20 | [APIs, autenticación/autorización, sesiones e IA](../modulos/20-apis-identidad-ia/README.md) | 54 lecciones, 36 laboratorios; KDF/MFA/WebAuthn modelo, OAuth/OIDC/JWT, refresh concurrente, ACL/DTO, ASGI, RAG y agentes, 197 pruebas y gate pendiente |
| 21 | [Hardening Linux, SSH, sudo, systemd y auditoría](../modulos/21-hardening-linux/README.md) | 51 lecciones, 38 laboratorios, 170 pruebas; permisos/NNP/RLIMIT propios, SSH cliente/keygen, validación unit y dpkg reales, restore local, gate pendiente |
| 22 | [Docker, cgroups, namespaces, virtualización, SBOM y CI/CD](../modulos/22-seguridad-contenedores/README.md) | 47 lecciones, 29 laboratorios, 160 pruebas; OCI layout de datos, YAML, firma Ed25519, Git, CAS/rollback SQLite y sonda C estática; Docker runtime pendiente |
| 23 | [Cloud/VPS, IAM, secretos y responsabilidad compartida](../modulos/23-seguridad-cloud/README.md) | 46 lecciones, 32 laboratorios, 153 pruebas; diseño, cifrado de sobre, backup SQLite, gate local/staging |
| 24 | [Monitoreo, logs, sincronización y detección](../modulos/24-monitoreo-deteccion/README.md) | 48 lecciones, 32 laboratorios, 176 pruebas; registros, métricas, detección, gate local/staging |
| 25 | [SOC, EDR/XDR e inteligencia de amenazas](../modulos/25-soc-edr-inteligencia/README.md) | 46 lecciones, 32 laboratorios, 173 pruebas; triage, endpoint, XDR, CTI, SOAR dry-run y gate pendiente |
| 26 | [SIEM, IDS/IPS, Wazuh y Suricata](../modulos/26-siem-ids-ips/README.md) | 44 lecciones, 33 laboratorios, 137 pruebas; pipeline SQLite, PCAP de dos datagramas offline, reglas/decoders y guías versionadas; gate pendiente |
| 27 | [Respuesta a incidentes, forense y restauración](../modulos/27-respuesta-forense-restauracion/README.md) | 42 lecciones, 33 laboratorios, 133 pruebas; cronología, hash, custodia, restore SQLite memoria/disco y gate pendiente |
| 28 | [Malware y ransomware desde una perspectiva defensiva](../modulos/28-malware-ransomware/README.md) | 42 lecciones, 29 laboratorios, 117 pruebas; sólo artefactos benignos, telemetría sintética, restore SQLite real, gate pendiente |
| 29 | [Auditoría técnica y evaluación de controles](../modulos/29-auditoria-controles/README.md) | 35 lecciones, 26 laboratorios, 100 pruebas; criterios, evidencia, cobertura, hallazgos, retest, SQLite y gate pendiente |
| 30 | [Libro de gestión de riesgos, ISO 27001/SGSI, continuidad, métricas y terceros](../modulos/30-riesgos-sgsi-continuidad/README.md) | 50 capítulos; 33 laboratorios, 132 pruebas, Monte Carlo/cola, BIA/DR, SoA, 20 plantillas y 10 talleres; gate pendiente |
| 31 | Legislación chilena y privacidad | Matriz de aplicabilidad a escenarios hipotéticos |
| 32 | Proyecto integrador | Evaluación, hardening, monitoreo, respuesta y restauración |

Anexos previstos: glosario, seguridad de OT, seguridad de la IA generativa, recursos bibliográficos y guías de instalación. Los módulos 31–32 siguen planificados. Cada unidad nueva privilegiará varias prácticas de código originales, reproducibles y explicadas, con anexos amplios de comandos cuando sean pertinentes.

## Requisitos de aprendizaje

El módulo inicial solo requiere un computador, un editor de texto y Python 3.10 o posterior para el segundo laboratorio. Los módulos siguientes explicarán los prerrequisitos antes de utilizarlos. Se privilegiarán herramientas gratuitas y alternativas para Linux, macOS y Windows cuando la compatibilidad pueda verificarse.
