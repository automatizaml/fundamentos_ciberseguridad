# Lección 28 — TAXII 2.1: API roots, collections, paginación y checkpoint

[Índice](README.md) · [Anterior](27-stix.md) · [Siguiente](29-almacenamiento.md)

## Desarrollo técnico

TAXII es protocolo HTTP para intercambio de CTI; API Root, Collection, objetos y manifest según spec, media types y version. Autenticación/authorization y TLS según implementación, scope por collection. Un servidor TAXII no garantiza confiabilidad o permiso de uso; verificar fuente/terms/TLP. Cliente consulta paginado, respeta more/next, checkpoint de ingestión, retries y budgets. added_after sirve recuperar según fecha de adición a colección, no necesariamente created/modified del objeto. No usar last modified ingenuamente como cursor de transporte. Si se cae tras commit y ack, replay posible; idempotencia sobre id+version, conflicto visible.

taxii.py simula páginas dict: start incluye objeto O, more true next p2; p2 contiene duplicado y revisión t2, more false. Devuelve dos versiones; detecta ciclo, límite, next ausente y conflicto mismo id/version. No HTTP, JSON schema TAXII ni media types; respuestas de fixture deliberadamente simplificadas. Límite10 evita loop infinito. En real cursor opaco, podría caducar, no construir URL manualmente ni consultar servicios externos sin aprobación; no publicar tokens. Procesamiento: validar contenido/límite→staging cuarentena→separar markings→almacenar versiones transaccionalmente→confirmar cursor sólo tras commit→revisar y publicar subset autorizado. Si servidor responde 429, respetar Retry-After/backoff con límite; no reintentos agresivos. Retención historia y revisión de revocados. No se abre conexión.

## Práctica y evidencia

- [Laboratorio 21: taxii](laboratorios/21-taxii.md) · [Código](codigo/taxii.py)
- [Laboratorio 22: intelstore](laboratorios/22-intelstore.md) · [Código](codigo/intelstore.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R775, R774 en el [catálogo de fuentes](../../docs/referencias.md).
