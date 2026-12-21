# 19.17 — Control de acceso por objeto: IDOR, BOLA, ACL y multitenancy

[Índice](README.md) · [Laboratorio 17](laboratorios/L17-acceso.md) · [Código](codigo/acceso.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

La base y API gestionan objetos con identificadores; un cliente necesita referenciar un documento para ver estado o descargar. IDOR/BOLA describen el riesgo de usar esa referencia sin validar la relación entre actor y objeto. No se arregla ocultando un botón o usando UUID impredecible; identificadores pueden aparecer en enlaces, logs, historiales y respuestas permitidas. **Un identificador no es un permiso.** A cada operación, resolver identidad de autoridad autenticada, tenant activo y su membresía, recurso, ACL de recurso, rol, estado y finalidad. Denegar por defecto y no conceder permiso por falta de regla.

La distinción de ámbito es fundamental: autorización horizontal separa pares de usuarios/empresas; vertical separa roles y acciones privilegiadas. Un lector puede ver cierto documento pero no editarlo o firmarlo; pertenecer a A no implica todos los documentos A. Considerar usuarios multicompañía, roles de soporte temporales, delegaciones y expiración, y revocaciones de acceso. En servicio de firma, "ver", "eliminar", "enviar", "firmar", "descargar" y "administrar permisos" son operaciones diferentes. Autorización se verifica en backend, en todas las rutas y servicios; si la decisión depende de estado que cambia, efectuarla dentro de transacción/operación adecuada. La política RLS de PostgreSQL puede complementar consultas, pero no reemplaza controles de acción ni proyecciones de aplicación.

```mermaid
flowchart TD
 A[Actor autenticado] --> B[Afiliación activa y tenant autorizado]
 B --> C[Buscar objeto por ámbito e id]
 C --> D[ACL, rol, estado y acción]
 D --> E{Permitir}
 E -->|Sí| F[Operación y DTO mínimo]
 E -->|No| G[Respuesta acotada]
```

acceso.py usa cuatro actores sintéticos: Ana A autor/a, Leo A lector, Bea B autor/a, Rev A revocado. Documentos A/1 (Ana, Leo, Rev), A/2 reservado para Ana firmado, B/1 y B/3 para Bea. El id 1 existe en ambas empresas. obtener exige coincidencia explícita de tenant, membresía de ACL y usuario activo; leer permite título/estado, editar sólo autor de borrador. El input sujeto es un fixture, no un mecanismo de autenticación. DTO devuelve id,titulo,estado; no expone ACL ni tenant interno innecesario. Un actor A que pide B/1 obtiene None; lector del mismo tenant sin ACL en A/2 también; revocado no accede aunque ACL lo incluya. Probar ambos e incluir casos autorizados. La matriz recorre 4 actores × 4 objetos × 2 acciones, 32 resultados esperados predefinidos.

En API, un 404 común para recurso inexistente/no autorizado puede reducir filtración de existencia; no garantiza indistinguibilidad temporal ni todas las vías indirectas. Evitar explicar al cliente que otra empresa tiene ese id. Auditar denegación mínimamente, sin contenido ni referencias de terceros. Para listas, filtros y exportaciones se aplica autorización antes de agrupar o paginar y para cada recurso; no obtener todo y filtrar UI. La recuperación RAG, caches y enlaces temporales necesitan la misma autoridad. No usar fixtures para evaluar activos reales.

## Referencias

R357, R358, R359; consultar [fuentes primarias](../../docs/referencias.md).
