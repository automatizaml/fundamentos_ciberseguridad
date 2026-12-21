# 18.28 — Plan de adopción para SaaS y verificación continua de PostgreSQL

[Índice](README.md) · [Plantillas](README.md#plantillas) y [laboratorio integrador](laboratorios/X-integrador.md).

**Objetivo:** Identificar los límites de la arquitectura y diseñar controles y casos de aceptación específicos, distinguiendo evidencia y propuesta.

Una forma de mejorar tus sistemas sin interrumpirlos es separar diagnóstico, diseño, implementación y aprobación. El diagnóstico revisa inventario de tablas, propietarios, grants efectivos, políticas y flujo de identidad mediante copia/entorno autorizado, versiones de driver, migraciones, pools, acceso de workers, reportes y copias. No extraer datos sensibles para elaborar ese inventario; basarse en metadatos adecuados, entrevistas y fixtures. No aplicar cambios masivos en producción porque una guía los indique.

## Fases de incorporación

| Fase | Evidencia mínima | Decisión |
|---|---|---|
| A. Arquitectura | Contrato de tenant, tabla de autoridades, DFD | Elegir frontera compartida/dedicada |
| B. Capa aplicación | Repositorio parametrizado, DTO, validación de roles | Eliminar SQL libre y caminos sin autorización |
| C. Datos | Claves/FK, RLS, grants, ausencia de bypass runtime, default privileges | Comprobar casos bajo rol real |
| D. Operación | Conexión privada, TLS/HBA efectivos, pool y timeouts, logs | Verificar errores y reutilización |
| E. Continuidad | Copias, restore y PITR de aula, dependencias externas | Medir RPO/RTO |
| F. Release | Regresión vinculada a revisión, pendientes y responsables | No liberar hasta evidencia requerida |

Para Firmatraza: modelar transiciones de firma, versión, evento, idempotencia, documento y atributos criptográficos; los tests de este módulo no sustituyen verificación de firma electrónica. Para Deepquery: ámbito de documentos/fragmentos, caché, permisos de recuperación, jobs y herramientas de IA; probar ausencia de exposición incluso con ids repetidos y revocación. Para un sistema de nómina o conector Odoo, minimizar campos, reconocer que reglas ORM no se aplican a SQL directo, y limitar la cuenta de análisis. Un usuario de administración puede representar múltiples empresas autorizadas, pero la operación se verifica por petición y recurso.

## Matriz de casos de aceptación real (pendiente)

Comprobar con el rol runtime de conexión y versión efectiva: habilitación y FORCE por tabla relevante; ausencia de owner, superuser, bypass o membresía que reintroduzca privilegios; SELECT propio y ajeno; INSERT y UPDATE tenant incorrectos; DELETE/TRUNCATE no previstos; funciones/vistas/materializaciones y particiones; roles de backup/migración; pool alternando A/B tras éxito, error y cancelación; actor revocado; row counts y eventos; concurrencia e idempotencia; HBA/TLS con aceptación/denegación en entorno privado; restore completo y verificación de ACL/políticas; tiempo de restauración; informes, exportaciones y RAG. Probar permisos positivos: un control que bloquea todo no cumple el negocio. No inferir aprobación de un catálogo silencioso.

Mantener regresión como parte del pipeline del módulo 17. Los tests unitarios y SQLite son rápidos, luego un job aislado PostgreSQL de versión fijada ejecuta pruebas nativas, luego integración con driver/pool y staging autorizado. Reportar el denominador y estado NO_EJECUTADO/BLOQUEADO si falta infraestructura. Cada cambio de esquema, rol, policy, driver o versión de PG requiere evaluar impacto. No migrar producción del usuario directamente desde este curso. 

**Entrega final:** informe con responsables, identidad de revisión, alcance, 15 controles del integrador, evidencia de los scripts nativos si se ejecutaron, y plan de pendientes priorizados. La aprobación del módulo por el estudiante no equivale a validación de ningún servidor real.

## Referencias

R300, R302, R304, R317, R319, R322, R323; consultar [fuentes primarias y versiones](../../docs/referencias.md).
