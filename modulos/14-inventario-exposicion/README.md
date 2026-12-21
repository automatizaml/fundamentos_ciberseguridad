# Módulo 14 — Inventario y exposición de activos autorizados

[Volver al curso](../../README.md) · [Módulo 13](../13-evaluacion-autorizada/README.md)

**Propósito.** Aprender a reconciliar activos, configuraciones, identidades y evidencias para saber qué se conoce y qué queda indeterminado sobre el acceso a un servicio. Aplicado al entorno de Linux, VPS, contenedores y SaaS con proxy, API y persistencia.

**Competencias.** Distinguir identidad y alias, estado declarado y observado, IPv4 e IPv6, namespace y procesos, TCP y UDP, publicación del host y puerto interno, L4 y autorización de recursos. Modelar SG/ACL, DNS, proxy, certificados, IAM, SBOM y dependencias; comparar revisiones con cobertura explícita y organizar evidencia.

**Prerrequisitos:** módulos 03, 04, 05–08, 11 y 13. **Dedicación orientativa:** 24–36 horas, no pilotada. **Entorno:** Python 3.12, Linux para laboratorio D, Bash; sin dependencias externas.

## Alcance

Los datos son ficticios, .test y direcciones de documentación o loopback. Se trabaja con recursos preidentificados y modelos offline; el único ejercicio runtime crea sus propios sockets efímeros TCP/UDP en loopback y comprueba su estado sin conectar ni enviar tráfico. No se escanean redes, no se realizan consultas DNS reales, no se recopilan inventarios del host ni se ejecutan cambios de configuración. Los modelos no evalúan infraestructura de terceros ni certifican seguridad, cumplimiento o exposición real.

## Teoría — 18 lecciones

- [01. Inventario y superficie de exposición: qué estamos evaluando](01-superficie.md)
- [02. CMDB, identidad estable y ciclo de vida de activos](02-identidad.md)
- [03. Reconciliar fuentes, frescura y confianza de inventario](03-observaciones.md)
- [04. Interfaces, direcciones, namespaces y alcance de un bind](04-direcciones.md)
- [05. Inventario de sockets: kernel Linux, TCP, UDP y ss](05-sockets.md)
- [06. Inventario de servicios, procesos y mecanismos de inicio](06-servicios.md)
- [07. DNS, nombres lógicos y registros de exposición](07-dns.md)
- [08. Docker y Compose: puertos declarados, publicados y efectivos](08-docker.md)
- [09. VPS y cloud: inventario del plano de control y políticas perimetrales](09-cloud.md)
- [10. Alcance por capas: ruta, perímetro, host, traducción y bind](10-capas.md)
- [11. Proxies inversos, balanceadores y rutas de aplicación](11-proxies.md)
- [12. Inventario de certificados, nombres y ciclo de renovación](12-certificados.md)
- [13. Identidades de servicio, datos y permisos: superficie no reducible a puertos](13-identidades-datos.md)
- [14. Software, paquetes, imágenes y SBOM](14-software.md)
- [15. Dependencias, impacto de cambio y continuidad de negocio](15-dependencias.md)
- [16. Línea base, deriva, excepciones y retest](16-deriva.md)
- [17. Métricas de inventario y exposición: un tablero defendible](17-metricas.md)
- [18. Caso integrador: inventario defensivo de un SaaS en VPS](18-integracion.md)

## Práctica — 17 laboratorios

Ejecutar desde la raíz del módulo. Cada laboratorio incluye código original, salida de referencia, experimento guiado, aserciones, regresión, análisis del resultado y límites de inferencia.

- [Laboratorio A — Identidad estable y colisiones](laboratorios/A-identidad.md)
- [Laboratorio B — Procedencia, vigencia y conflicto](laboratorios/B-observaciones.md)
- [Laboratorio C — Familias, bind y namespace](laboratorios/C-direcciones.md)
- [Laboratorio D — Sockets propios TCP y UDP en ejecución](laboratorios/D-sockets.md)
- [Laboratorio E — Estado de unidades y activación por socket](laboratorios/E-servicios.md)
- [Laboratorio F — DNS sintético, TTL y nombres](laboratorios/F-dns.md)
- [Laboratorio G — Publicaciones declaradas Docker](laboratorios/G-publicaciones.md)
- [Laboratorio H — Composición de controles en capas](laboratorios/H-capas.md)
- [Laboratorio I — SG y ACL simbólicas](laboratorios/I-cloud.md)
- [Laboratorio J — Rutas declaradas y autorización](laboratorios/J-proxy.md)
- [Laboratorio K — Metadatos de certificados](laboratorios/K-certificados.md)
- [Laboratorio L — Permisos esperados versus observados](laboratorios/L-identidades.md)
- [Laboratorio M — Componentes, versiones y digest](laboratorios/M-software.md)
- [Laboratorio N — Impacto de cambios y continuidad](laboratorios/N-dependencias.md)
- [Laboratorio O — Cambios entre dos snapshots](laboratorios/O-deriva.md)
- [Laboratorio P — Cobertura, antigüedad y excepciones](laboratorios/P-metricas.md)
- [Laboratorio Q — Portal documental: inventario completo de aula](laboratorios/Q-integrador.md)

## Catálogos y recetas

- [A — Inventario, evidencia y calidad](anexos/A-inventario-evidencia.md)
- [B — Direcciones, DNS, publicaciones y capas](anexos/B-red-exposicion.md)
- [C — Aplicación, software, continuidad e integración](anexos/C-aplicacion-dependencias.md)
- [D — Comandos reproducibles: Python, Linux y archivos de aula](anexos/D-comandos.md)
- [E — Consultas de plataforma sobre recursos propios preidentificados](anexos/E-plataformas.md)
- [F — Recetas de diagnóstico y reconciliación](anexos/F-recetas.md)

197 expresiones evaluadas, 104 comandos ejecutados, 20 consultas adicionales de plataforma documentadas y no ejecutadas, 27 recetas. [Preparación de expresiones](anexos/preparacion.py).

## Plantillas reutilizables en aula

- [01-inventario.csv](plantillas/01-inventario.csv)
- [02-observaciones.csv](plantillas/02-observaciones.csv)
- [03-exposicion.csv](plantillas/03-exposicion.csv)
- [04-certificados.csv](plantillas/04-certificados.csv)
- [05-software.csv](plantillas/05-software.csv)
- [06-dependencias.csv](plantillas/06-dependencias.csv)
- [Registro de revisión de deriva (aula)](plantillas/07-deriva.md)
- [Ficha de excepción temporal (aula)](plantillas/08-excepcion.md)

Completar solo con ejemplos ficticios. Un inventario sensible no debe guardarse en repositorios públicos.

## Evaluación y verificación

[Evaluación (100 puntos)](evaluacion.md) · [Soluciones y rúbrica](soluciones.md) · [Glosario](glosario.md) · [Registro de pruebas](registro-pruebas.md) · [Referencias R206–R225](../../docs/referencias.md).

```bash
python3 -B -m unittest discover -s tests -v
python3 -B codigo/integrador.py
```

142 pruebas aprobadas sin saltos, 17 scripts y bloques guiados ejecutados. La única práctica de observación real corresponde a sockets propios. Docker, AWS, Nginx, PostgreSQL, Windows y macOS no fueron ejecutados en esta edición; se enseña su interpretación con modelos y referencias. No se certifica conformidad con NIST/CIS.

**Siguiente unidad:** [módulo 15 — Vulnerabilidades, CVE/CWE, CVSS y EPSS](../15-vulnerabilidades/README.md).
