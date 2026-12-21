# 19.19 — Descargas seguras, Content-Disposition, vistas previas y aislamiento

[Índice](README.md) · [Laboratorio 19](laboratorios/L19-descarga.md) · [Código](codigo/descarga.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

Cargar un archivo no equivale a autorizar su descarga. Al entregar bytes, el servidor debe comprobar identidad, tenant, recurso y ACL actual, y que el objeto exacto ha sido promovido según política. No derivar la clave de almacenamiento de un parámetro libre. Una descarga masiva debe aplicar permisos por objeto, limitar tamaño y auditar finalidad. Un token temporal o enlace de almacenamiento se estudia aparte; no asumir que si se conoce URL se tiene permiso de aplicación. 

Content-Type indica tipo de recurso, Content-Disposition puede indicar attachment y nombre sugerido, y X-Content-Type-Options:nosniff reduce ciertos comportamientos de inferencia (en particular contextos de script/estilo según navegador). Estos encabezados no escanean bytes, ni impiden toda ejecución en un archivo que el usuario abra posteriormente. Una política de entrega de archivos de tipo desconocido como attachment y application/octet-stream evita ofrecerlos como HTML del mismo origen de forma intencionada. Si la descarga debe abrir en visor, usar flujo específico con formato validado y aislamiento: dominio/origen separado sin cookies de aplicación o compartimento con sandbox adecuadamente restringido, permisos mínimos, CSP distinta, sin acceso a secretos. No servir contenido controlado por usuario como documento activo dentro del origen principal. Un iframe sandbox con combinaciones de capacidades amplias puede perder aislamiento según contexto; revisar qué scripts/origen/navegación/formularios necesita. No entregar archivos previamente rechazados mediante URL alternativa.

Para Content-Disposition, preferir nombre generado seguro. Si se requiere nombre original, tratarlo como dato, formato estándar con encoding apropiado, límites, excluir controles, no usar como ruta y comprobar clientes. La respuesta privada lleva política de cache no-store en este diseño; el navegador o software de usuario puede guardar una copia intencional, y la política HTTP no impide ese almacenamiento local. Verificar headers del proxy/CDN y comportamiento de caching. Reanudación (Range) y respuestas parciales requieren autorización por cada solicitud, consistencia de versión y límites de recursos; no aceptar rangos arbitrarios sin contrato. Las previsualizaciones/miniaturas son derivados con su propio ámbito, no públicos por defecto.

descarga.py trabaja con documento de fixture, devuelve 200 con Content-Type application/octet-stream, nombre fijo documento-id.bin (id es entero de registro), attachment, nosniff y private,no-store. Devuelve 404 y cuerpo vacío ante recurso ajeno. No proviene de un archivo cargado ni de pipeline real de cuarentena; aquí se prueba autorización y contrato de cabecera. En ASGI se usan estos bytes de prueba y headers; no se prueba navegador ni comportamiento local de apertura. Un control que sólo observa 200 no acredita ausencia de datos: comparar headers, bytes propios y caso negativo con longitud cero.

**Práctica:** A/1 descarga con status 200, A no puede B/1, Leo no puede A/2. Diseña por separado una vista previa aislada y explica quién tiene cookies, qué CSP aplica y cómo se autoriza un artefacto derivado.

## Referencias

R349, R362, R363; consultar [fuentes primarias](../../docs/referencias.md).
