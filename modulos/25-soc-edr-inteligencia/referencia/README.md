# Artefactos de referencia no ejecutados con plataforma

[Índice](../README.md). No hay agente EDR, XDR, MISP, OpenCTI, cliente TAXII, validador STIX oficial, YARA ni Sigma backend. No se instalaron herramientas ni se consultó endpoint real. Estos archivos describen perfiles de aula y no configuran plataformas. La única validación local estructural (JSON/YAML) se registra en anexo H.

| Artefacto | Propósito | Validación pendiente |
|---|---|---|
| [regla Sigma](reglas/autorizacion.yml) | Detección de evento fabricado | CLI/mapper de logsource, scope y backend |
| [regla YARA](reglas/aula.yar) | Coincidencia de marcador fijo inocuo | Motor sólo sobre dos textos propios |
| [KQL ficticio](hunting/aula.kql) | Operadores y scope | Motor no disponible |
| [KQL Defender](hunting/perfil-defender.kql) | Conteos agregados de proceso por dispositivo de aula | Tabla/role/scope/version según licencia |
| [Propuesta SOAR](soar/propuesta.json) | Contrato DRY_RUN_ONLY, ninguna acción | Aprobación y validación sandbox |
| [Política CTI](cti/politica.json) | Ingestión offline, límites, conflicto y revoked | Mapeo real TAXII/STIX, marking y gobernanza |
| [Indicador JSON](../fixtures/indicator-aula.json) | Subconjunto STIX 2.1 indicador de SHA256 del documento ficticio | Validador oficial y política de ingestión |
| [Páginas TAXII](../fixtures/taxii-paginas.json) | Respuesta simulada (no esquema completo estándar) | Servidor local aislado propio |

Si posteriormente están disponibles los binarios en un sandbox autorizado, el ejemplo YARA se limita a:
~~~bash
yara referencia/reglas/aula.yar fixtures/texto-regla.txt
yara referencia/reglas/aula.yar fixtures/texto-negativo.txt
~~~
Esperado no observado: primer match Aula25_ControlPositivo, segundo sin match. No escanear procesos, discos, directorios reales ni descargar muestras. No cargar XML/YAML en producción, no instalar agente, no activar Live Response, Active Response, cuarentena o aislamiento. Las consultas KQL se estudian con registros artificiales y roles de lectura acotados. Las expresiones y flags requieren verificar versiones. La política CTI nunca realiza solicitudes HTTP. El fichero de propuesta no es un playbook real ni se ejecuta. Todos los IDs y fechas son de aula.
