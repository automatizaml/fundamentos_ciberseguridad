# 19.28 — Proyecto integrador: defensa en profundidad del portal documental

[Índice](README.md) · [Laboratorio 28](laboratorios/L28-integrador.md) · [Código](codigo/integrador.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

Este módulo reúne controles en un caso genérico de portal de firma y recuperación de documentos. En la cadena de confianza, autenticación y autorización por objeto constituyen autoridad; token CSRF y política de petición verifican intención y contexto; codificación contextual protege representación; CSP reduce ciertas vías de ejecución; egreso se limita por catálogo; almacenamiento y cuarentena protegen procesamiento; descarga y caches preservan ámbito. Ningún control por sí solo equivale a seguridad global del producto. El riesgo cambia si usuario, backend, worker o cuenta privilegiada están comprometidos, por eso la arquitectura (módulo 17) decide dónde se aplican los controles y qué evidencia se exige.

```mermaid
flowchart TD
 A[Identidad y ámbito] --> B[Autorización por objeto]
 B --> C[Contrato de petición]
 C --> D[API y transacción]
 D --> E[DTO y representación segura]
 D --> F[Carga acotada]
 F --> G[Cuarentena por digest]
 G --> H[Promoción autorizada]
 H --> I[Descarga o RAG bajo ACL]
 D --> J[Catálogo de egreso]
 J --> K[Adaptador acotado]
```

El programa integrador ejecuta 14 checks locales: HTML, bloques, CSRF, contrato de petición, CORS de modelo, egreso de modelo, carga, ZIP, cuarentena de modelo, autorización por objeto, descarga, cache, capacidad temporal y ASGI. Registra estado PASA_LOCAL/FALLA, jamás confunde "pasa de modelo" con control operado en producción. Seis restantes NO_EJECUTADO: navegador CSP, navegador CSRF/cookies, egreso DNS/TLS real, AV/CDR real, autenticación/sesión real, almacenamiento de producción. Con 14 de 20 localmente verdes, gate PENDIENTE. Si un check local falla, gate FALLA. Mantener denominador de diseño y revisión; no convertir 14/14 en aprobación completa del portal.

En una aplicación real, una matriz de aceptación debe incluir operaciones de descubrimiento/listado, exportación, acceso a documento, descarga/preview, cambio de título, firma, adjunto, revisión de contenido, permisos y revocación. Para cada sujeto/tenant, probar caso legítimo, ajeno, sin ACL, lector vs autor, estado incompatible, error parcial, token ausente/revocado y acceso posterior. Verificar efecto (conteos, estado, eventos) y proyección, no sólo HTTP status. Hacer pruebas navegador de versión fijada en staging propio, autorización backend con roles reales, despliegue de headers y proxies efectivo, red de egreso y TLS del destino controlado, análisis/retención y almacenamiento propio, restauración de datos (módulo 18). No realizar ejercicios genéricos contra productos ajenos.

El expediente incluye revisión de fuente, versiones de dependencias, fixture, tipo de evidencia (real local/modelo/pendiente), fecha y riesgo residual. Las pruebas negativas de aula usan valores legítimos con caracteres especiales, opciones no admitidas, datos sintéticos y estructuras acotadas; no ejecutan código inyectado, no construyen payloads ni prueban activos externos. Los scripts de CI del módulo 17 pueden integrar estas pruebas con entornos fijados; no se publica pipeline operativo.

**Entrega:** matriz de aceptación y ficha de arquitectura para un SaaS ficticio, salida de regresión, estado de check y responsable de los seis pendientes. No afirmar certificación ASVS ni evaluación de tus sistemas reales.

## Referencias

R329, R339, R344, R349, R357, R373; consultar [fuentes primarias](../../docs/referencias.md).
