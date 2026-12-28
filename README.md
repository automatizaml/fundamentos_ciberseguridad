# Fundamentos de Ciberseguridad

**Curso técnico en español · De los fundamentos a la práctica profesional**

Proyecto dirigido por Luciano Badilla — AutomatizaML.

Aprender ciberseguridad exige comprender primero los sistemas que se protegen. Este curso combina explicaciones de mecanismos internos, programación, infraestructura, evaluación de seguridad autorizada, defensa y gestión de riesgos. No es una colección de comandos ni una preparación exclusiva para una certificación.

## LAB32 3.0 RC1 · Empezar por aquí

[Instalar en Ubuntu y realizar la primera demostración](modulos/32-proyecto-integrador/runbooks/28-lab32-3.0-ubuntu.md) · [Índice revisado de los 32 módulos](docs/revision-3.0.md) · [Resultados de validación](modulos/32-proyecto-integrador/registro-pruebas.md#lab32-30-rc1)

La edición local incluye dos empresas ficticias, interfaz HTTPS, trabajador SIEM y archivo cifrado en SQLite y disco local. Se verificaron 412 pruebas en Linux. La instalación limpia en Ubuntu y la infraestructura avanzada siguen pendientes. Solo laboratorio aislado.

## Comenzar

1. Lee la [guía del estudiante](docs/guia-estudiante.md) y las [normas de seguridad](docs/seguridad-laboratorios.md).
2. Consulta el [programa de 32 módulos](docs/programa.md).
3. Comienza por el [módulo 01: Introducción a la ciberseguridad](modulos/01-fundamentos/README.md) y continúa con el [módulo 02: Arquitectura de computadores](modulos/02-arquitectura/README.md), el [módulo 03: Sistemas operativos Linux y Windows](modulos/03-sistemas-operativos/README.md), el [módulo 04: Programación aplicada](modulos/04-programacion/README.md), el [módulo 05: Arquitectura de redes](modulos/05-redes/README.md), el [módulo 06: Protocolos de comunicación](modulos/06-protocolos/README.md), el [módulo 07: Enrutamiento, NAT, puertos e ICMP](modulos/07-enrutamiento/README.md), el [módulo 08: Firewalls, VPN, proxies, segmentación y Zero Trust](modulos/08-controles-red/README.md), el [módulo 09: Fundamentos matemáticos de la criptografía](modulos/09-matematica-criptografica/README.md), el [módulo 10: Criptografía aplicada](modulos/10-criptografia-aplicada/README.md), el [módulo 11: PKI, certificados digitales y TLS](modulos/11-pki-tls/README.md), el [módulo 12: Firmas digitales/electrónicas y criptografía postcuántica](modulos/12-firmas-pqc/README.md), el [módulo 13: Metodologías de evaluación de seguridad autorizada](modulos/13-evaluacion-autorizada/README.md), el [módulo 14: Inventario y exposición de activos autorizados](modulos/14-inventario-exposicion/README.md), el [módulo 15: Vulnerabilidades, CVE/CWE, CVSS y EPSS](modulos/15-vulnerabilidades/README.md), el [módulo 16: Validación controlada de vulnerabilidades y remediación](modulos/16-validacion-remediacion/README.md), el [módulo 17: Arquitectura web, amenazas y DevSecOps](modulos/17-arquitectura-devsecops/README.md), el [módulo 18: Inyección SQL y seguridad de bases de datos](modulos/18-seguridad-bases-datos/README.md), el [módulo 19: XSS, CSRF, SSRF, archivos y control de acceso](modulos/19-seguridad-web/README.md), el [módulo 20: APIs, autenticación, autorización, sesiones e IA](modulos/20-apis-identidad-ia/README.md), el [módulo 21: Hardening Linux, SSH, sudo, systemd y auditoría](modulos/21-hardening-linux/README.md), el [módulo 22: Seguridad de contenedores y supply chain](modulos/22-seguridad-contenedores/README.md), el [módulo 23: Seguridad cloud, VPS, IAM y continuidad](modulos/23-seguridad-cloud/README.md), el [módulo 24: Monitoreo, logs, sincronización y detección](modulos/24-monitoreo-deteccion/README.md), el [módulo 25: SOC, EDR/XDR e inteligencia de amenazas](modulos/25-soc-edr-inteligencia/README.md), el [módulo 26: SIEM, IDS/IPS, Wazuh y Suricata](modulos/26-siem-ids-ips/README.md), el [módulo 27: Respuesta a incidentes, forense y restauración](modulos/27-respuesta-forense-restauracion/README.md), el [módulo 28: Malware y ransomware desde perspectiva defensiva](modulos/28-malware-ransomware/README.md), el [módulo 29: Auditoría técnica y evaluación de controles](modulos/29-auditoria-controles/README.md), el [módulo 30: libro de gestión de riesgos, SGSI y continuidad](modulos/30-riesgos-sgsi-continuidad/README.md), el [módulo 31: legislación chilena y privacidad](modulos/31-legislacion-privacidad/README.md) y el [módulo 32: proyecto integrador](modulos/32-proyecto-integrador/README.md).
4. Estudia la teoría, ejecuta los laboratorios, conserva las evidencias y completa la evaluación antes de revisar las soluciones.

## Ruta de aprendizaje

| Parte | Módulos | Competencia principal |
|---|---:|---|
| I. Fundamentos | 01–04 | Computadores, sistemas, programación y seguridad |
| II. Redes | 05–08 | Tráfico, protocolos, segmentación y protección |
| III. Criptografía | 09–12 | Integridad, cifrado, confianza y firmas |
| IV. Evaluación autorizada | 13–16 | Identificar, validar y documentar riesgos en laboratorios propios |
| V. Seguridad de aplicaciones | 17–20 | Diseñar y comprobar controles de aplicaciones y APIs |
| VI. Infraestructura | 21–24 | Endurecer, administrar y observar Linux, contenedores y cloud |
| VII. Defensa | 25–28 | Detectar y responder a incidentes, analizar evidencias |
| VIII. Profesión | 29–32 | Auditoría, riesgo, normativa chilena y proyecto integrador |

Se utilizará una empresa ficticia de servicios con un portal documental y de personas como caso transversal. Todos los datos serán sintéticos.

## Estado del curso

Itinerario de los 32 módulos redactado; revisión y mantenimiento en desarrollo. Los módulos 01 y 02 fueron aprobados por Luciano Badilla. El módulo 03 está disponible para revisión (263 ejemplos de comandos). El módulo 04 fue aprobado tras su publicación (nueve lecciones, ocho laboratorios, 34 pruebas y 240 ejemplos de catálogo). El módulo 05 inaugura la parte de redes y queda disponible para revisión: nueve lecciones, ocho laboratorios, siete programas Python, 42 pruebas aprobadas y 302 ejemplos de consulta, filtrado y cálculo distribuidos en cuatro catálogos, más ocho recetas. El módulo 06 está desarrollado y disponible para revisión, con doce lecciones, diez laboratorios y diez programas Python originales, 77 pruebas aprobadas, 444 ejemplos técnicos adicionales, diez recetas y un PCAP sintético de 13 tramas DNS/TCP/HTTP. El módulo 07 está disponible para revisión: doce lecciones, once laboratorios (diez programas Python y una práctica de arquitectura con código), 84 pruebas aprobadas, seis tramas PCAP sintéticas, 474 ejemplos en cinco catálogos y diez recetas de diagnóstico. El módulo 08 completa la parte de redes: doce lecciones, once laboratorios, once programas Python (diez offline y un proxy HTTP propio en loopback), 99 pruebas aprobadas, 446 ejemplos en cinco catálogos, doce recetas y cuatro patrones declarativos comentados. Disponible para revisión. El módulo 09 inicia la parte de criptografía: doce lecciones, doce laboratorios, doce programas Python, 125 pruebas aprobadas, 429 ejemplos de expresión/comando en cinco catálogos y doce recetas; disponible para revisión. El módulo 10 profundiza especialmente en criptografía aplicada: dieciséis lecciones, dieciséis laboratorios, dieciséis programas Python, 148 pruebas aprobadas, 256 expresiones y 74 comandos (69 ejecutados), diecisiete recetas; disponible para revisión. El módulo 11 desarrolla PKI, certificados y TLS con dieciséis lecciones, dieciséis laboratorios, dieciséis programas Python, 127 pruebas aprobadas, 248 expresiones, 74 comandos ejecutados y 18 recetas; TLS real en memoria y loopback propio. El módulo 12 culmina la parte III con 20 lecciones, 22 laboratorios, 22 programas Python, 197 pruebas aprobadas, 357 expresiones y 98 comandos ejecutados, 24 recetas; firmas clásicas y postcuánticas reales, CMS, PDF y TSA RFC 3161 de aula. Disponible para revisión. El módulo 13 inicia la parte IV con 18 lecciones, 17 laboratorios y 17 programas Python originales, 129 pruebas aprobadas, 177 expresiones y 107 comandos ejecutados, 26 recetas y ocho plantillas; verificación de controles offline, HTTP propio efímero y SQLite en memoria; disponible para revisión. El módulo 14 desarrolla inventario y exposición con 18 lecciones, 17 laboratorios y 17 programas Python, 142 pruebas aprobadas, 197 expresiones y 104 comandos ejecutados, 20 consultas de plataforma documentadas, 27 recetas y ocho plantillas; modelos offline y sockets propios TCP/UDP loopback corroborados por el kernel y ss. Disponible para revisión. El módulo 15 desarrolla vulnerabilidades y remediación con 22 lecciones, 19 laboratorios y 20 programas Python, 171 pruebas aprobadas, 246 expresiones y 108 comandos de la primera edición, más 12 entradas de comandos de scoring, 20 referencias de plataforma, 39 recetas y ocho plantillas; cálculo CVSS 3.1 base/temporal/ambiental y CVSS 4.0 con tablas externas fijadas, contraste de 116.998 vectores con FIRST, probabilidades sintéticas y comparador dpkg. Disponible para revisión. El módulo 16 cierra la parte IV con 18 lecciones, 18 laboratorios, 18 programas Python, 130 pruebas, 245 expresiones, 87 comandos ejecutados, 20 consultas de plataforma no ejecutadas, 32 recetas y 8 plantillas; aplicación documental multitenant en SQLite de memoria, 12 contratos de integración, rollback real ante fallo operativo de aula; baseline de seguridad simulado y gate pendiente. Disponible para revisión. El módulo 17 inicia la parte V con 21 lecciones, 21 laboratorios, 21 programas Python, 175 pruebas, 252 expresiones, 102 comandos ejecutados, 30 referencias no ejecutadas, 37 recetas y ocho plantillas; DFD, STRIDE, contratos HTTP propios loopback, ZIP reproducible y gate pendiente. Disponible para revisión. El módulo 18 profundiza en seguridad de datos con 28 lecciones, 24 laboratorios, 24 programas Python, 132 pruebas, 153 comandos ejecutados, 116 referencias no ejecutadas, 50 recetas y 11 plantillas; SQLite real, dos conexiones propias, restore y CAS; tres scripts PostgreSQL 17 preparados no ejecutados, gate pendiente. Disponible para revisión. El módulo 19 está disponible para revisión: 30 lecciones, 28 laboratorios, 27 programas Python y uno JavaScript, 178 pruebas Python y nueve pruebas Node, 194 comandos/consultas ejecutados, 54 referencias de plataforma, 22 verificaciones de navegador pendientes, 50 recetas y 12 plantillas; ASGI en memoria, 14 solicitudes, gate pendiente. El módulo 20 se amplió especialmente: 54 lecciones, 36 laboratorios y programas, 197 pruebas aprobadas, 269 comandos ejecutados, 70 referencias no ejecutadas, 43 verificaciones de staging, 75 recetas, 8 talleres longitudinales y 18 plantillas; JWT y KDF reales, SQLite transaccional y concurrente, ASGI con 16 solicitudes, RAG/agents modelados; gate 26/38 local pendiente. Disponible para revisión. El módulo 21 inicia la parte VI, con 51 lecciones, 38 laboratorios (37 Python y uno Bash), 170 pruebas, 248 comandos ejecutados, 149 consultas de referencia no ejecutadas, 78 recetas, 42 criterios de staging, 8 talleres y 18 plantillas; kernel/archivos y procesos propios, OpenSSH cliente/keygen, systemd verify y dpkg reales; gate 23/38 local pendiente. Disponible para revisión. El módulo 22 profundiza Docker, virtualización y supply chain: 47 lecciones, 29 laboratorios (29 Python y sonda C integrada), 160 pruebas, 219 comandos ejecutados, 131 consultas no ejecutadas, 68 recetas, 48 criterios de staging, 8 talleres y 18 plantillas; OCI layout de datos real, PyYAML, Ed25519, Git local, SQLite rollback y ELF estático nativo; motor Docker no disponible, gate 28/51 pendiente. Disponible para revisión. El módulo 23 está disponible para revisión: 46 lecciones, 32 laboratorios, 153 pruebas, 218 comandos ejecutados, 125 consultas de referencia, 71 recetas, 26 verificaciones staging pendientes, 8 talleres y 18 plantillas; AES-GCM, Ed25519, HMAC, IP y SQLite restore locales; sin CLI ni servicios cloud, gate 31/57 PENDIENTE. El módulo 24 está disponible para revisión: 48 lecciones, 32 laboratorios Python, 176 pruebas, 297 comandos ejecutados, 138 consultas adicionales, 74 recetas, 32 verificaciones staging, 8 talleres y 18 plantillas; rotación real, SQLite, métricas texto, HMAC, FIM y pipeline local; Prometheus/Grafana/Loki/Wazuh no ejecutados; gate 31/63 PENDIENTE. El módulo 25 está disponible para revisión: 46 lecciones, 32 laboratorios, 173 pruebas, 289 invocaciones, gate 31/64 pendiente. El módulo 26 está disponible para revisión: 44 lecciones, 33 laboratorios, 137 pruebas, 258 invocaciones, 99 comandos de referencia, 72 recetas, 38 verificaciones pendientes, 8 talleres y 18 plantillas; SQLite y PCAP propio offline, motores Wazuh/Suricata/OpenSearch no ejecutados, gate 33/71 PENDIENTE. El módulo 27 está disponible para revisión: 42 lecciones, 33 laboratorios, 133 pruebas, 248 invocaciones ejecutadas, 100 consultas de referencia, 69 recetas, 38 verificaciones pendientes, 8 talleres, 18 plantillas; backup SQLite memoria/disco con WAL, replay con rollback, hashes y cadena de aula, modelos de custodia y cronología. Motores y restauración de SaaS no ejecutados, gate 33/71 PENDIENTE. El módulo 28 completa parte VII: 42 lecciones, 29 laboratorios, 117 pruebas, 232 invocaciones, 101 consultas referencia, 69 recetas, 38 comprobaciones staging, 8 talleres y 18 plantillas; análisis de bytes benignos, ELF nativo propio, detección sobre fixtures, restore SQLite real; motores AV/SIEM y plataformas nativas pendientes, gate 29/67 PENDIENTE. El módulo 29 inaugura parte VIII: 35 lecciones, 26 laboratorios, 100 pruebas, 182 invocaciones, 76 consultas de referencia, 61 recetas, 36 verificaciones pendientes, 8 talleres y 18 plantillas; evidencia, muestreo, estados y métricas, SQLite real restore/tenant/CAS; gate 26/62 PENDIENTE. El módulo 30 se desarrolla como libro especializado: 50 capítulos (20.481 palabras de teoría), 33 laboratorios, 132 pruebas, 214 invocaciones registradas, 20 plantillas, 10 talleres, 38 comprobaciones de staging; Monte Carlo reproducible, modelos BIA/SGSI y SQLite local; gate 33/71 PENDIENTE. El módulo 31 está disponible para revisión: 45 capítulos, 34 laboratorios, 158 pruebas aprobadas, 22 plantillas, 10 talleres, 38 verificaciones pendientes; corte normativo 26-12-2026, reforma general 15-10-2027 conforme a Ley 21.855. Módulo 32 desarrollado para revisión: aplicación LAB32 funcional local (FastAPI, SQLite, TLS loopback, cifrado, autorización, intención de firma, restore en cuarentena), 50 capítulos, 32 laboratorios, 319 pruebas aprobadas, 24 plantillas, 19 runbooks, 12 talleres y 48 verificaciones de staging pendientes. LAB32 v1.6 añade [recolección de exportaciones locales de formato nativo](modulos/32-proyecto-integrador/runbooks/14-siem-v1.6-recoleccion.md), seis perfiles, cursores durables, rotación coordinada, proyección mínima y procedencia SIEM; aceptación nativa de productores y gate pendientes. LAB32 v1.7 incorpora [worker autónomo y supervisión de colectores](modulos/32-proyecto-integrador/runbooks/15-siem-v1.7-operacion.md), protocolo de progreso v2, recuperación ante caída comprobada, esquema SQLite 8 y 250 pruebas; gate HOLD. LAB32 v1.8 incorpora [ingeniería SIEM de escala](modulos/32-proyecto-integrador/runbooks/16-siem-v1.8-escala.md): esquema PG 9 candidato, índice temporal y unicidad global, rol worker separado y claims concurrentes, exporter HTTP real y configuraciones Prometheus/Grafana, benchmark SQLite de 16 tenants/6.144 filas, 271 pruebas aprobadas (contratos PG simulados; aceptación nativa pendiente). Gate HOLD. LAB32 v1.9 incorpora [staging reproducible y recuperación operativa](modulos/32-proyecto-integrador/runbooks/17-siem-v1.9-staging.md): instalador Ubuntu sin sudo, Compose de siete servicios, contratos PG y restore aislado, Prometheus/Grafana provisionados, 284 pruebas aprobadas y ensayo local real TLS/SIGKILL con 16 activos, 112 filas verificadas y cero pendientes. [Aceptación nativa CI](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52166687656) PASS: PG 17 (64 lotes/194 filas), restore en cuarentena, siete servicios, Prometheus y Grafana provisionados, HTTPS/SOC. Gate HOLD para producción. Se completa la redacción del itinerario de 32 módulos; revisión editorial y verificación nativa continúan. Se priorizan prácticas de programación y anexos técnicos con alcance y precauciones.

- [Catálogo Linux](modulos/03-sistemas-operativos/anexos/A-comandos-linux.md)
- [Catálogo PowerShell](modulos/03-sistemas-operativos/anexos/B-comandos-powershell.md)
- [Catálogo CMD y equivalencias](modulos/03-sistemas-operativos/anexos/C-comandos-cmd.md)
- [Recetas de diagnóstico](modulos/03-sistemas-operativos/anexos/D-recetas.md)

- [Catálogo Python](modulos/04-programacion/anexos/A-python.md)
- [Catálogo de expresiones regulares](modulos/04-programacion/anexos/B-regex.md)
- [Catálogo de Bash y PowerShell para automatización](modulos/04-programacion/anexos/C-shell.md)
- [Catálogo Git, pruebas y entorno Python](modulos/04-programacion/anexos/D-git-pruebas.md)
- [Recetas de desarrollo defensivo](modulos/04-programacion/anexos/E-recetas.md)

- [Catálogo de redes Linux](modulos/05-redes/anexos/A-red-linux.md)
- [Catálogo de redes Windows y macOS](modulos/05-redes/anexos/B-red-windows-macos.md)
- [Catálogo de análisis de paquetes](modulos/05-redes/anexos/C-analisis-paquetes.md)
- [Tablas de dirección y expresiones Python](modulos/05-redes/anexos/D-tablas-y-python.md)
- [Recetas de diagnóstico de red](modulos/05-redes/anexos/E-recetas.md)

- [Sockets TCP/UDP y estados](modulos/06-protocolos/anexos/A-transporte-sockets.md)
- [HTTP, curl y medición](modulos/06-protocolos/anexos/B-http-curl.md)
- [Filtros DNS, TCP y HTTP para PCAP](modulos/06-protocolos/anexos/C-pcap-filtros.md)
- [Diagnóstico DNS y DHCP](modulos/06-protocolos/anexos/D-dns-dhcp.md)
- [Python, cabeceras y fórmulas](modulos/06-protocolos/anexos/E-python-formulas.md)
- [Recetas de diagnóstico y protocolos](modulos/06-protocolos/anexos/F-recetas.md)

- [Rutas y políticas Linux](modulos/07-enrutamiento/anexos/A-rutas-linux.md)
- [Diagnóstico Windows y macOS](modulos/07-enrutamiento/anexos/B-plataformas-diagnostico.md)
- [Filtros de enrutamiento e ICMP para PCAP](modulos/07-enrutamiento/anexos/C-pcap-filtros.md)
- [NAT, conntrack y contenedores](modulos/07-enrutamiento/anexos/D-nat-contenedores.md)
- [Python y fórmulas de enrutamiento](modulos/07-enrutamiento/anexos/E-python-formulas.md)
- [Recetas de diagnóstico por evidencia](modulos/07-enrutamiento/anexos/F-recetas.md)

- [Firewall Linux y Netfilter](modulos/08-controles-red/anexos/A-linux.md)
- [Firewall Windows y macOS](modulos/08-controles-red/anexos/B-plataformas.md)
- [VPN y túneles](modulos/08-controles-red/anexos/C-vpn.md)
- [Proxy y contenedores](modulos/08-controles-red/anexos/D-proxy-contenedores.md)
- [Python y políticas de controles de red](modulos/08-controles-red/anexos/E-python.md)
- [Recetas de diagnóstico de controles](modulos/08-controles-red/anexos/F-recetas.md)
- [Patrones declarativos comentados](modulos/08-controles-red/anexos/G-diseno-declarativo.md)

- [Enteros, bits, módulo y Euclides](modulos/09-matematica-criptografica/anexos/A-enteros-modular.md)
- [Primos, grupos y campos finitos](modulos/09-matematica-criptografica/anexos/B-primos-campos.md)
- [Probabilidad, entropía y azar](modulos/09-matematica-criptografica/anexos/C-probabilidad-entropia.md)
- [Curvas y polinomios](modulos/09-matematica-criptografica/anexos/D-curvas-polinomios.md)
- [Comandos de ejecución y pruebas matemáticas](modulos/09-matematica-criptografica/anexos/E-comandos.md)
- [Recetas de diagnóstico matemático](modulos/09-matematica-criptografica/anexos/F-recetas.md)

- [Hash, representación y MAC](modulos/10-criptografia-aplicada/anexos/A-hashes.md)
- [AES, modos, GHASH y ChaCha20](modulos/10-criptografia-aplicada/anexos/B-bloques-campos.md)
- [AEAD, nonces, claves y capacidad](modulos/10-criptografia-aplicada/anexos/C-aead-claves.md)
- [KDF, contraseñas, RSA y X25519](modulos/10-criptografia-aplicada/anexos/D-kdf-asimetrica.md)
- [Comandos Python y OpenSSL](modulos/10-criptografia-aplicada/anexos/E-comandos.md)
- [Recetas de diagnóstico criptográfico](modulos/10-criptografia-aplicada/anexos/F-recetas.md)

- [PKI y validación X.509](modulos/11-pki-tls/anexos/A-x509-identidad.md)
- [Revocación, ACME e inventario](modulos/11-pki-tls/anexos/B-estado-acme.md)
- [TLS, HKDF, mTLS y ALPN](modulos/11-pki-tls/anexos/C-tls.md)
- [Comandos OpenSSL, curl y Python](modulos/11-pki-tls/anexos/D-comandos.md)
- [Recetas de diagnóstico TLS](modulos/11-pki-tls/anexos/E-recetas.md)

- [Firmas clásicas, formatos y JWS](modulos/12-firmas-pqc/anexos/A-firmas-formatos.md)
- [PKI, CMS, PDF y sellado de tiempo](modulos/12-firmas-pqc/anexos/B-pki-cms-pdf.md)
- [Evidencia, flujo documental y archivo](modulos/12-firmas-pqc/anexos/C-evidencia-archivo.md)
- [Criptografía postcuántica](modulos/12-firmas-pqc/anexos/D-postcuantica.md)
- [Comandos Python, OpenSSL y PDFsig](modulos/12-firmas-pqc/anexos/E-comandos.md)
- [Recetas de diagnóstico de firmas y evidencia](modulos/12-firmas-pqc/anexos/F-recetas.md)

- [Alcance, matriz, oráculos y guardia](modulos/13-evaluacion-autorizada/anexos/A-alcance-casos.md)
- [Muestreo, triage y métricas](modulos/13-evaluacion-autorizada/anexos/B-estadistica-metricas.md)
- [Evidencia, configuración, prioridad y retest](modulos/13-evaluacion-autorizada/anexos/C-evidencia-retest.md)
- [Comandos Python, unittest y POSIX](modulos/13-evaluacion-autorizada/anexos/D-comandos.md)
- [Recetas de diagnóstico de evaluación autorizada](modulos/13-evaluacion-autorizada/anexos/E-recetas.md)

- [Inventario y evidencia](modulos/14-inventario-exposicion/anexos/A-inventario-evidencia.md)
- [Red, DNS y exposición](modulos/14-inventario-exposicion/anexos/B-red-exposicion.md)
- [Aplicación, software y dependencias](modulos/14-inventario-exposicion/anexos/C-aplicacion-dependencias.md)
- [Comandos Python y Linux reproducibles](modulos/14-inventario-exposicion/anexos/D-comandos.md)
- [Consultas de plataforma sobre fixtures](modulos/14-inventario-exposicion/anexos/E-plataformas.md)
- [Recetas de reconciliación de inventario](modulos/14-inventario-exposicion/anexos/F-recetas.md)

- [Validación, identidad, versiones y aplicabilidad](modulos/15-vulnerabilidades/anexos/A-identidad-version.md)
- [Catálogo CVSS 3.1/4.0](modulos/15-vulnerabilidades/anexos/B-cvss.md)
- [EPSS, señales, decisión y cartera](modulos/15-vulnerabilidades/anexos/C-ep-gestion.md)
- [Comandos Python y dpkg reproducibles](modulos/15-vulnerabilidades/anexos/D-comandos.md)
- [Referencias de plataforma y fuentes](modulos/15-vulnerabilidades/anexos/E-referencias-plataformas.md)
- [Recetas de diagnóstico y gestión](modulos/15-vulnerabilidades/anexos/F-recetas.md)
- [CVSS 4.0: comandos, oráculos y diagnóstico del scoring](modulos/15-vulnerabilidades/anexos/G-cvss40-puntuacion.md)

- [Alcance, oráculos, cobertura y entrada](modulos/16-validacion-remediacion/anexos/A-alcance-contratos-entrada.md)
- [Matriz de política, persistencia y transacción](modulos/16-validacion-remediacion/anexos/B-politica-persistencia.md)
- [Resiliencia, evidencia y cambio](modulos/16-validacion-remediacion/anexos/C-regresion-evidencia.md)
- [Comandos de validación y regresión](modulos/16-validacion-remediacion/anexos/D-comandos.md)
- [Referencias de plataforma de validación](modulos/16-validacion-remediacion/anexos/E-plataformas.md)
- [Recetas de diagnóstico de validación](modulos/16-validacion-remediacion/anexos/F-recetas.md)
- [DFD, datos y amenazas](modulos/17-arquitectura-devsecops/anexos/A-dfd-amenazas.md)
- [Controles web y segmentación](modulos/17-arquitectura-devsecops/anexos/B-web-controles.md)
- [DevSecOps, SBOM y procedencia](modulos/17-arquitectura-devsecops/anexos/C-devsecops.md)
- [Comandos de arquitectura y DevSecOps](modulos/17-arquitectura-devsecops/anexos/D-comandos.md)
- [Referencias de plataforma de arquitectura](modulos/17-arquitectura-devsecops/anexos/E-plataformas.md)
- [Recetas de diagnóstico arquitectónico](modulos/17-arquitectura-devsecops/anexos/F-recetas.md)
- [Comandos Python y regresión de seguridad de datos](modulos/18-seguridad-bases-datos/anexos/A-comandos-python.md)
- [Consultas específicas y oráculos de datos](modulos/18-seguridad-bases-datos/anexos/B-observacion.md)
- [Catálogo PostgreSQL 17 y psql](modulos/18-seguridad-bases-datos/anexos/C-postgresql.md)
- [Herramientas de plataforma de bases de datos](modulos/18-seguridad-bases-datos/anexos/D-plataformas.md)
- [Recetas de diagnóstico de seguridad de datos](modulos/18-seguridad-bases-datos/anexos/E-recetas.md)

- [Comandos locales de seguridad web](modulos/19-seguridad-web/anexos/A-comandos.md)
- [Oráculos de controles web](modulos/19-seguridad-web/anexos/B-oraculos.md)
- [Herramientas y plataforma web](modulos/19-seguridad-web/anexos/C-plataformas.md)
- [Protocolo de verificación navegador](modulos/19-seguridad-web/anexos/D-navegador.md)
- [Recetas de diagnóstico web](modulos/19-seguridad-web/anexos/E-recetas.md)

- [Comandos de identidad, APIs y agentes](modulos/20-apis-identidad-ia/anexos/A-comandos.md)
- [Oráculos individuales de regresión](modulos/20-apis-identidad-ia/anexos/B-oraculos.md)
- [Referencias de plataformas de identidad y APIs](modulos/20-apis-identidad-ia/anexos/C-plataformas.md)
- [Protocolo de aceptación de staging de identidad y agentes](modulos/20-apis-identidad-ia/anexos/D-staging.md)
- [Recetas de diagnóstico de protocolos y permisos](modulos/20-apis-identidad-ia/anexos/E-recetas.md)
- [Talleres longitudinales de identidad/API/RAG](modulos/20-apis-identidad-ia/anexos/F-casos-resueltos.md)

- [Seguridad cloud/VPS: comandos ejecutados](modulos/23-seguridad-cloud/anexos/A-comandos-ejecutados.md)
- [Catálogo de CLI cloud/IaC de referencia](modulos/23-seguridad-cloud/anexos/C-consultas.md)
- [Recetas cloud](modulos/23-seguridad-cloud/anexos/D-recetas.md)
- [Protocolo staging cloud](modulos/23-seguridad-cloud/anexos/E-staging.md)
- [Talleres cloud integradores](modulos/23-seguridad-cloud/anexos/F-talleres.md)

- [Monitoreo: comandos ejecutados](modulos/24-monitoreo-deteccion/anexos/A-comandos-ejecutados.md)
- [Comandos de fixtures](modulos/24-monitoreo-deteccion/anexos/H-comandos-fixtures.md)
- [Catálogo de consultas de monitoreo](modulos/24-monitoreo-deteccion/anexos/C-consultas.md)
- [PromQL y LogQL razonados](modulos/24-monitoreo-deteccion/anexos/G-consultas-razonadas.md)
- [Arquitectura gradual VPS](modulos/24-monitoreo-deteccion/anexos/I-implementacion-gradual.md)
- [Recetas de diagnóstico](modulos/24-monitoreo-deteccion/anexos/D-recetas.md)
- [Protocolo staging observabilidad](modulos/24-monitoreo-deteccion/anexos/E-staging.md)

- [Registro de avance y decisiones](docs/avance.md)
- [Fuentes y referencias iniciales](docs/referencias.md)
- [Metodología editorial y aportes](CONTRIBUTING.md)

## Módulo 25: anexos operativos

Disponible para revisión: 46 lecciones, 32 laboratorios/programas Python, 173 pruebas aprobadas, 289 invocaciones ejecutadas, 102 referencias de comandos, 70 recetas, 33 verificaciones pendientes, 8 talleres, 18 plantillas. Gate 31/64 PASA_LOCAL; PENDIENTE.

- [Comandos ejecutados](modulos/25-soc-edr-inteligencia/anexos/A-comandos-ejecutados.md)
- [Regresión](modulos/25-soc-edr-inteligencia/anexos/B-regresion.md)
- [Catálogo SOC/EDR/CTI](modulos/25-soc-edr-inteligencia/anexos/C-catalogo.md)
- [Recetas](modulos/25-soc-edr-inteligencia/anexos/D-recetas.md)
- [Staging](modulos/25-soc-edr-inteligencia/anexos/E-staging.md)
- [Talleres](modulos/25-soc-edr-inteligencia/anexos/F-talleres.md)
- [Adopción SOC](modulos/25-soc-edr-inteligencia/anexos/G-adopcion-soc.md)
- [Consultas fixtures](modulos/25-soc-edr-inteligencia/anexos/H-comandos-fixtures.md)
- [Hunting e inteligencia](modulos/25-soc-edr-inteligencia/anexos/I-hunting-cti.md)

## Módulo 26: SIEM e IDS/IPS

- [Comandos Python ejecutados](modulos/26-siem-ids-ips/anexos/A-python-ejecutados.md)
- [Regresión](modulos/26-siem-ids-ips/anexos/B-regresion.md)
- [Catálogo SIEM/IDS](modulos/26-siem-ids-ips/anexos/C-catalogo-referencia.md)
- [Recetas](modulos/26-siem-ids-ips/anexos/D-recetas.md)
- [Staging](modulos/26-siem-ids-ips/anexos/E-staging.md)
- [Talleres](modulos/26-siem-ids-ips/anexos/F-talleres.md)
- [CLI fixtures](modulos/26-siem-ids-ips/anexos/H-cli-ejecutados.md)
- [Guía Wazuh](modulos/26-siem-ids-ips/anexos/J-guia-wazuh.md)
- [Guía Suricata](modulos/26-siem-ids-ips/anexos/K-guia-suricata.md)
- [Guía indexer](modulos/26-siem-ids-ips/anexos/L-guia-indexer.md)
- [Plan VPS](modulos/26-siem-ids-ips/anexos/M-plan-vps.md)

## Módulo 27: respuesta, forense y restauración

- [Ejemplos Python ejecutados](modulos/27-respuesta-forense-restauracion/anexos/A-python-ejecutados.md)
- [Regresión](modulos/27-respuesta-forense-restauracion/anexos/B-regresion.md)
- [Catálogo de consultas](modulos/27-respuesta-forense-restauracion/anexos/C-catalogo.md)
- [Recetas](modulos/27-respuesta-forense-restauracion/anexos/D-recetas.md)
- [Staging](modulos/27-respuesta-forense-restauracion/anexos/E-staging.md)
- [Talleres](modulos/27-respuesta-forense-restauracion/anexos/F-talleres.md)
- [Playbook IR](modulos/27-respuesta-forense-restauracion/anexos/J-playbook-respuesta.md)
- [Forense](modulos/27-respuesta-forense-restauracion/anexos/K-guia-forense.md)
- [PostgreSQL](modulos/27-respuesta-forense-restauracion/anexos/L-guia-postgres.md)
- [SQL Server y Softland](modulos/27-respuesta-forense-restauracion/anexos/M-guia-sqlserver.md)
- [Chile y comunicación](modulos/27-respuesta-forense-restauracion/anexos/N-comunicacion-chile.md)
- [Plan recuperación SaaS/ERP](modulos/27-respuesta-forense-restauracion/anexos/O-plan-recuperacion-saas.md)

## Módulo 28: malware y ransomware defensivos

- [Demostraciones Python](modulos/28-malware-ransomware/anexos/A-python-ejecutados.md)
- [Regresión](modulos/28-malware-ransomware/anexos/B-regresion.md)
- [Catálogo](modulos/28-malware-ransomware/anexos/C-catalogo.md)
- [Recetas](modulos/28-malware-ransomware/anexos/D-recetas.md)
- [Staging](modulos/28-malware-ransomware/anexos/E-staging.md)
- [Talleres](modulos/28-malware-ransomware/anexos/F-talleres.md)
- [Análisis benigno y reglas YARA/ClamAV](modulos/28-malware-ransomware/anexos/J-guia-analisis.md)
- [Endpoint Linux/Windows](modulos/28-malware-ransomware/anexos/K-guia-endpoints.md)
- [Wazuh, Suricata y EDR](modulos/28-malware-ransomware/anexos/L-guia-siem.md)
- [Backups e inmutabilidad](modulos/28-malware-ransomware/anexos/M-guia-backup.md)
- [Playbook tabletop](modulos/28-malware-ransomware/anexos/N-playbook.md)
- [Plan SaaS/ERP](modulos/28-malware-ransomware/anexos/O-plan-saas.md)

## Módulo 29: evaluación de controles

- [Demostraciones Python](modulos/29-auditoria-controles/anexos/A-python-ejecutados.md)
- [Regresión](modulos/29-auditoria-controles/anexos/B-regresion.md)
- [Catálogo](modulos/29-auditoria-controles/anexos/C-catalogo.md)
- [Recetas](modulos/29-auditoria-controles/anexos/D-recetas.md)
- [Staging](modulos/29-auditoria-controles/anexos/E-staging.md)
- [Talleres](modulos/29-auditoria-controles/anexos/F-talleres.md)
- [Metodología](modulos/29-auditoria-controles/anexos/J-metodologia.md)
- [Guía técnica](modulos/29-auditoria-controles/anexos/K-guia-tecnica.md)
- [Programa SaaS/ERP](modulos/29-auditoria-controles/anexos/L-plan-saas.md)
- [Informe de ejemplo](modulos/29-auditoria-controles/anexos/M-informe-ejemplo.md)

## Módulo 30: libro especializado de gestión de riesgos, SGSI y continuidad

- [Libro: índice y ruta (50 capítulos)](modulos/30-riesgos-sgsi-continuidad/README.md)
- [Modelo cuantitativo paso a paso](modulos/30-riesgos-sgsi-continuidad/anexos/K-modelo-cuantitativo.md)
- [Implementación del SGSI](modulos/30-riesgos-sgsi-continuidad/anexos/J-implementacion-sgsi.md)
- [Plan de continuidad](modulos/30-riesgos-sgsi-continuidad/anexos/L-plan-continuidad.md)
- [Informe ejecutivo de ejemplo](modulos/30-riesgos-sgsi-continuidad/anexos/M-informe-direccion.md)
- [20 plantillas](modulos/30-riesgos-sgsi-continuidad/plantillas/README.md) · [10 talleres](modulos/30-riesgos-sgsi-continuidad/anexos/F-talleres.md)
- [Comandos ejecutados](modulos/30-riesgos-sgsi-continuidad/anexos/A-python-ejecutados.md) · [Regresión](modulos/30-riesgos-sgsi-continuidad/anexos/B-regresion.md) · [Referencia](modulos/30-riesgos-sgsi-continuidad/anexos/C-catalogo-referencia.md)
- [Staging pendiente](modulos/30-riesgos-sgsi-continuidad/anexos/E-staging.md) · [Evaluación](modulos/30-riesgos-sgsi-continuidad/evaluacion.md)

## Módulo 31: legislación chilena, protección de datos, privacidad y cumplimiento

- [Libro, índice y ruta (45 capítulos)](modulos/31-legislacion-privacidad/README.md)
- [Calendario de vigencia](modulos/31-legislacion-privacidad/02-calendario-juridico.md) · [Fuentes oficiales](modulos/31-legislacion-privacidad/referencia/fuentes.md)
- [Firma electrónica y gestor documental](modulos/31-legislacion-privacidad/anexos/J-firmatraza.md) · [RAG empresarial](modulos/31-legislacion-privacidad/anexos/K-deepquery.md) · [Nómina y BI](modulos/31-legislacion-privacidad/anexos/L-nomina.md)
- [22 plantillas](modulos/31-legislacion-privacidad/plantillas/README.md) · [10 talleres](modulos/31-legislacion-privacidad/anexos/F-talleres.md) · [Registro de pruebas](modulos/31-legislacion-privacidad/registro-pruebas.md)
- [Catálogo](modulos/31-legislacion-privacidad/anexos/C-catalogo-referencia.md) · [Recetas](modulos/31-legislacion-privacidad/anexos/D-recetas.md) · [Staging](modulos/31-legislacion-privacidad/anexos/E-staging.md)

## Módulo 32: proyecto integrador de ciberseguridad empresarial

- [Libro, índice y aplicación LAB32 (50 capítulos)](modulos/32-proyecto-integrador/README.md)
- [Ampliación v1.2: MFA TOTP y recuperación](modulos/32-proyecto-integrador/runbooks/10-identidad-mfa-v1.2.md)
- [Ampliación v1.3: Inventario y agentes Python](modulos/32-proyecto-integrador/runbooks/11-activos-agentes-v1.3.md)
- [Ampliación v1.4: Centro de Operaciones de Seguridad (SOC)](modulos/32-proyecto-integrador/runbooks/12-soc-v1.4.md)
- [Ampliación v1.5: SIEM propio, indexado de eventos y correlación](modulos/32-proyecto-integrador/runbooks/13-siem-v1.5.md)
- [Ampliación v1.1: identidades, migraciones y configuración](modulos/32-proyecto-integrador/runbooks/09-ampliacion-v1.1.md)
- [Frontend web: arranque, seguridad y diez pantallas](modulos/32-proyecto-integrador/runbooks/08-frontend.md)
- [Guía local](modulos/32-proyecto-integrador/runbooks/01-local.md) · [Compose candidato](modulos/32-proyecto-integrador/runbooks/02-compose.md) · [PostgreSQL/RLS candidato](modulos/32-proyecto-integrador/runbooks/03-postgres.md)
- [Arquitectura de despliegue](modulos/32-proyecto-integrador/anexos/J-despliegue.md) · [Arquitecturas de negocio](modulos/32-proyecto-integrador/anexos/K-arquitecturas-negocio.md) · [Traza 31 módulos](modulos/32-proyecto-integrador/anexos/L-matriz-curso.md)
- [Registro de pruebas](modulos/32-proyecto-integrador/registro-pruebas.md) · [48 criterios staging](modulos/32-proyecto-integrador/anexos/E-staging.md) · [24 plantillas](modulos/32-proyecto-integrador/plantillas/README.md) · [Evaluación final](modulos/32-proyecto-integrador/evaluacion.md)

### LAB32 v2.0 · Rendimiento y resiliencia

[Runbook 18](modulos/32-proyecto-integrador/runbooks/18-siem-v2.0-rendimiento-resiliencia.md): pool PostgreSQL separado por rol, capacidad medida, caída real del servicio y recuperación, Prometheus → Alertmanager privado y aceptación visual Chromium. 294 pruebas y [cuatro jobs CI PASS](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52169061355), 3.456 eventos/MAC por modo de carga. Gate de producción HOLD.

### LAB32 v2.1 · Archivo histórico y PITR

[Runbook 19](modulos/32-proyecto-integrador/runbooks/19-siem-v2.1-evidencia-historica-pitr.md): snapshot hot consistente, archivo warm/cold cifrado con ancla y MAC originales, consulta acotada. Un millón de filas sintéticas offline verificadas; copia cold de 100.000; aceptación real SQLite y PG con igualdad exacta de 48 filas. Backup físico y WAL hasta named target en PostgreSQL 17 aislado; 1.100 filas recuperadas y 99 posteriores excluidas. Inventario CycloneDX parcial, auditoría de paquetes y remediación del bootstrap pip 26.3.1 fijado por hash: 23/23 componentes examinados, 0 omitidos/avisos conocidos en auditoría final. [Cinco jobs CI PASS](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52176805136). Gate producción HOLD; no es ingestión de un millón, HA ni transición automatizada.

### LAB32 v2.2 · Historia continua y consulta unificada

[Runbook 20](modulos/32-proyecto-integrador/runbooks/20-siem-v2.2-historia-continua.md): retención caliente por tenant, captura outbox en la misma transacción de poda, transferencia idempotente a objetos cifrados, búsqueda hot/pendiente/archivo, verificación y recuperación de interrupción. 329 pruebas locales; aceptación exacta de 48 eventos por backend SQLite/PG, RLS y frontend Chromium real. [Validación CI](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52187184441). Sólo sintético; S3, WORM, HA y restauración coordinada pendientes. Gate producción HOLD.

### LAB32 v2.3 · Custodia dual S3 y restauración coordinada

[Runbook 21](modulos/32-proyecto-integrador/runbooks/21-siem-v2.3-custodia-distribuida.md): creación condicional, retención COMPLIANCE, dos copias verificadas antes de retirar outbox, binding persistente, lectura degradada sólo por transporte y backup SQLite más objetos cifrados con ancla externa. 339 pruebas locales. [CI final](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52191711294): 4 jobs PASS (339 regresión, Chromium real, S3 SQLite y PG; 48 eventos exactos por backend, restore SQLite offline de 48 filas y PG en cuarentena de 7 tablas y 2 objetos). No independencia física, HA, rotación de claves o restore PG general. Gate HOLD.

### LAB32 v2.4 · Resiliencia criptográfica y PITR coordinado

[Runbook 22](modulos/32-proyecto-integrador/runbooks/22-siem-v2.4-resiliencia-criptografica-pitr.md): rotación versionada sin modificar WORM, ancla SQL, recibos de versión y panel de resiliencia. 348 pruebas locales. S3 real con SQLite y PG17: 54 eventos mixtos por backend, restore SQLite con ambos S3 apagados; PG17 backup físico, WAL y 54 eventos de objetivo con 6 posteriores excluidos, 9 tablas exactas, 4 objetos verificados, candidato sin promoción. [CI final](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52200724206): 4 jobs PASS, incluida la validación visual móvil corregida. Gate HOLD producción.

### LAB32 v2.5 · Vigilancia autónoma de custodia (candidato)

[Runbook 23](modulos/32-proyecto-integrador/runbooks/23-siem-v2.5-vigilancia-custodia.md): observación acotada por tenant, snapshot local atómico, exportador loopback sin I/O de S3 durante scrape, métricas de frescura/cobertura y siete reglas Prometheus. 356 pruebas locales aprobadas (8 nuevas); [CI específico 2/2 PASS](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52204087272). SQLite y metadatos S3 controlados; no inventario exhaustivo, comparación periódica de VersionId ni aceptación nativa v2.5. Gate HOLD.

### LAB32 v2.5.1 candidata

[Runbook 24](modulos/32-proyecto-integrador/runbooks/24-siem-v2.5.1-auditoria-versiones.md) · Auditoría de versiones por empresa con referencia externa y hasta 128 lotes SQL. 46/46 pruebas focalizadas, incluidas 9 nuevas. SQLite real y metadatos S3 simulados. Producción en HOLD.

### LAB32 v2.6 candidata

[Runbook 25](modulos/32-proyecto-integrador/runbooks/25-siem-v2.6-inventario-reanudable.md) · Recorrido reanudable por empresa, prioridad por retención y detección de cambios de versión. 62/62 pruebas focalizadas, 16 nuevas. Se verificaron 129 lotes en cinco páginas con SQLite y metadatos S3 simulados. Aceptación nativa pendiente. Producción en HOLD.

### LAB32 v2.7 candidata

[Runbook 26](modulos/32-proyecto-integrador/runbooks/26-siem-v2.7-operacion-incidentes.md) · Operación programable por empresa, incidentes con reconocimiento y cierre verificado, métricas agregadas, tablero y canales locales de ensayo. 77/77 pruebas focalizadas, 15 nuevas. Aceptación nativa pendiente. Producción en HOLD.

### LAB32 v2.8 candidata

[Runbook 27](modulos/32-proyecto-integrador/runbooks/27-siem-v2.8-rendimiento-y-recuperacion.md) · [Mediciones](modulos/32-proyecto-integrador/evidencias/v2.8-laboratorio.json) · Dos productores concurrentes, recuperación tras fallo de réplica y comparación de páginas de 4 y 16 lotes. 405 pruebas locales en dos ejecuciones. SQLite y copias locales con metadatos simulados. Aceptación nativa pendiente. Producción en HOLD.

## Uso y seguridad

Utiliza los ejercicios únicamente en equipos propios, laboratorios aislados o sistemas cuya evaluación esté expresamente autorizada. No uses datos reales, secretos, dominios o credenciales de producción.

La licencia de distribución y reutilización definitiva está pendiente de decisión del titular. La visibilidad pública del repositorio no equivale a una licencia abierta para adaptar y redistribuir.
