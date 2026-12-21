# 47. Proyecto integrador: expediente de seguridad y release controlado

[Índice](README.md) · [Anterior](46-sonda.md)

**Objetivo observable:** explicar el mecanismo y sus límites; combina 28 oráculos y marca 23 pendientes reales.

El proyecto final consiste en diseñar un stack de staging ficticio con reverse proxy, API, DB e indexador, más pipeline de construcción y aceptación. Define activos, fronteras, amenaza y controles del host previos (módulo 21). Construye una matriz de comunicación por identidad/servicio, política de puertos v4/v6, permisos de volumes, secreto por actor, presupuesto de recursos y salud. Define artifact identity: commit, materiales, builder, plataforma, índice/manifest digest, SBOM, findings/VEX y firma con verificación de identidad. No se incluye producción ni datos privados. Completa plan de cambio, respaldo, restauración, canario y rollback con tiempos.

~~~text
0. inventario/owner/entorno -> 1. código/artefactos propios
2. controles declarativos + pruebas -> 3. staging real autorizado
4. revisión de evidencia/procedencia -> 5. decisión del propietario
~~~

El integrador ejecuta 28 condiciones de aula (mezcla de modelos y mecanismos nativos) y marca 23 controles no ejecutados. Aun si las 28 se cumplen, gate PENDIENTE. No es una calificación de Docker ni prueba de una VM de producción; no suma pruebas individuales como controles. Las ausencias incluyen motor, rootless, runtime, namespaces/cgroups efectivos, red/firewall, volumes, registry, BuildKit, escáner, Sigstore, CI runner y restore/canary real. El módulo trae protocolo de staging con criterios concretos, no resultados. Una prueba de YAML, SHA o Ed25519 no acredita por sí sola Compose, procedencia de terceros ni enforcement runtime.

Entregable: diagrama, inventario, matriz, perfil, resultados originales, hallazgos y limitaciones, expediente de release, restauración y acta. Señala NO_OBSERVADO y NO_EJECUTADO; no uses datos de clientes, claves o URLs reales. El operador final revisa cada control crítico y excepciones con vencimiento; sin backup/verificación de ruta administrativa o evidencia de artefacto, no autorizar. El módulo 23 continuará con cloud/VPS, IAM, secretos y responsabilidad compartida.

## Consolidación práctica

Realiza el [laboratorio 29](laboratorios/29-gate.md) con [código original](codigo/gate.py). Verifica NO_EJECUTADO en runtime_oci y PENDIENTE aunque no haya FALLA local. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R516, R584, R593, en [referencias](../../docs/referencias.md).
