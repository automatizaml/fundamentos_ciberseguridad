# Lección 15 — Identidades de instancia, metadata y protección de workloads

[Índice](README.md) · [Anterior](14-privados.md) · [Siguiente](16-frontdoor.md)

Los servicios de metadata de ciertas plataformas permiten a una instancia obtener información de su configuración y, según identidad asignada, credenciales/tokens temporales. Es una frontera privilegiada local de infraestructura, no un endpoint de aplicación para clientes. Una aplicación que acepta URL arbitraria puede generar solicitudes no previstas (SSRF; módulo 19). Si además el rol de instancia es amplio, el impacto potencial aumenta. No buscar ni consultar endpoints reales de metadata, credenciales o tokens en este curso.

AWS IMDSv2 usa sesión/token según protocolo; se puede requerir modo v2 y limitar configuraciones relevantes por instancia/account. En Azure y Google Cloud las solicitudes/identidades tienen mecanismos distintos; no extrapolar protección entre proveedores. Habilitar una modalidad segura del metadata service es defensa en profundidad, no tratamiento completo de SSRF. Aísla workload, asigna roles mínimos, restringe rutas/egress hacia plano metadata en la medida soportada, valida destinos en aplicación y usa controles de DNS/redirect. Un contenedor de aplicación no necesita la identidad de toda VM por defecto; revisar alcance del mecanismo de identidad en host/orquestador. Si no se necesita metadata, evalúa deshabilitación compatible, pero no cambiar ciegamente un control que usa agentes de gestión.

El modelo accede sólo a nombre simbólico agent-aula/read-config y una sesión de fixture cuando se requiere; actor web rechazado incluso con sesión. No implementa IMDSv2 ni demuestra red. Puntos de evidencia: configuración de instancia declarada y efectiva, rol asociado, dependencia autorizada, deny de aplicación no autorizada sobre fixture simbólico, logging minimizado. No pruebes extracción de credenciales ni tokens. Si se sospecha exposición, revoca/delega de forma coordinada, revisa logs de API y alcance, no copiar valores.

## Práctica y evidencia

- [Laboratorio 13: metadatos](laboratorios/13-metadatos.md) · [Código](codigo/metadatos.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R631, R632, R633 en el [catálogo de fuentes](../../docs/referencias.md).
