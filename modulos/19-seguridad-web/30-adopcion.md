# 19.30 — Aplicación a FastAPI, Next.js y VPS: plan de revisión y aceptación

[Índice](README.md) · [Plantillas](README.md#plantillas) · [Integrador](laboratorios/L28-integrador.md).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

Para trasladar conceptos a tus proyectos, no desplegar el fixture del curso. Primero delimita rutas/servicios, operaciones y orígenes, y enumera copia y destino de cada documento. Identifica autoridad real: autenticación/identidad, membresía, permisos, versión y estado. Revisa si la aplicación usa BFF, cookies del frontend, API cross-origin o token bearer y qué solicitudes son mutadoras. En el proxy, configura host/cabeceras confiables, red y TLS; no aceptar encabezados de identidad sin una frontera autenticada. Usa las decisiones del módulo 17 y controles de datos del 18. Módulo 20 desarrollará sesiones y autenticación API con mayor profundidad.

### Revisión por capas

| Capa | Qué revisar | Evidencia esperada |
|---|---|---|
| Next.js/frontend | Fuentes/sumideros DOM, eliminación de HTML crudo, DTO y scripts, visor aislado | Contrato + navegador real |
| FastAPI/BFF | Dependencias de identidad, schemas estrictos, política CSRF cuando aplique, CORS exacto, autorización por operación | API con actor/roles reales y pruebas de efecto |
| PostgreSQL | RLS/grants, FK compuestas, transacción y estado | Regresión por rol real del módulo 18 |
| Almacén/worker | ID interno, ACL, límites, cuarentena, digest, decoder aislado | Pruebas con objeto propio sintético y revisión nativa |
| Egreso | Catálogo, resolver/cliente coherentes, TLS, firewall, no redirects innecesarios | Adaptador propio y política efectiva |
| Observabilidad/release | Registros mínimos, evidencia, métricas y gate | Identidad de revisión, casos positivos/negativos y pendientes |

Para Firmatraza, separar trámite de envío, aceptación, firma, estado, descarga y administración. Verificar que preview no se interpreta como autoridad y que versión firmada conserva hash; protección CSRF no constituye firma electrónica. Para Deepquery, revisar render Markdown/resultado, URL importador, procesadores de archivos, permisos de documento/fragmento, herramientas limitadas y revocaciones. Para Odoo o portal de nómina, filtros multiempresa, exportaciones, contenido de campos y acciones críticas requieren la misma separación; no asumir que una interfaz restringida impide API insegura. Si se agregan dominios de proveedores o visor externo, revisar privacidad, contratos de datos y control de origen.

### Plan de prueba real (no ejecutado)

1. Crear staging propio aislado con dos empresas ficticias y roles/credenciales de prueba. No copiar datos de producción. Fijar versiones de frontend, API, proxy, base y navegador, documentar alcance.
2. Probar login, logout/revocación, cookies/Origin y flujo de token por navegador, mutaciones con intención/ACL y efecto en DB. Corpus de texto legítimo con comillas y markup literal, proyección y sumideros; CSP enforcement y report-only separados.
3. Probar parser multipart bajo límites, archivo privado, revisión vinculada, descarga por ACL y edad/versionado; no usar malware ni ejecutar contenido desconocido. Verificar cabeceras efectivas y vista previa, contadores y rollback.
4. Probar sólo destinos propios preidentificados en red de aula, integración y egress allowlist; comprobar vinculación de identidad TLS y no usar resolución distinta; revisar firewall y proxies con autoridades propias. Subir el control a release si evidencia suficiente, no si configuraciones declarativas parecen verdes.
5. Repetir tras cambios en dependencias, schema, storage, proxy o navegador; conservar versión, resultado y pendientes. No prometer que la ausencia de fallo en un ensayo demuestra protección completa de toda aplicación.

La aprobación editorial del estudiante no equivale a liberación de un servicio. El módulo deja 20 controles de integrador con seis pendientes y un plan de validación por capa, sin acceso a cuentas, repositorios privados, servicios o configuraciones de tus proyectos.

## Referencias

R336, R343, R357, R370, R376; consultar [fuentes primarias](../../docs/referencias.md).
