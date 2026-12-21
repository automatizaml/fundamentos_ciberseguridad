# 18.24 — Proyecto integrador: seguridad de datos de un SaaS multitenant

[Índice](README.md) · [Laboratorio X](laboratorios/X-integrador.md) · [Código](codigo/integrador.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio X.

El caso combina documentos con estado/versionado, fragmentos para recuperación y eventos. Dos empresas comparten base. Actores tienen permisos por rol, y la identidad se resuelve en aplicación. El proyecto no pretende reproducir Firmatraza ni Deepquery reales: los datos y resultados son ficticios, pero los mecanismos de diseño son transferibles.

```mermaid
flowchart TD
 A[ID autenticada + membresía] --> B[Autorización]
 B --> C[Contrato de consulta fija]
 C --> D[Transacción acotada]
 D --> E[(Documento y evento)]
 E --> F[DTO]
 E --> G[Fragmentos autorizados]
 G --> H[Ranking RAG]
 E --> I[Copia y restore]
```

Oráculos del integrador: parametrización con título legítimo apostrofado, opción de consulta cerrada, aislamiento por predicado, FK compuesta, firma condicional y no duplicada, CAS dos conexiones, restauración de copia, ranking con ámbito, modelo de limpieza del pool y revisión de configuración. Los resultados son PASA_LOCAL o FALLA. Cinco controles quedan NO_EJECUTADO: RLS PostgreSQL real, roles PG reales, TLS/HBA, pool real y PITR. Se preserva el denominador de 15: no convertir 10 locales en 100% de seguridad. Si uno falla, gate FALLA; si todos locales pasan, PENDIENTE porque falta otra evidencia. La cobertura de pruebas no es autorización de producción.

## Cadena de evidencia por cambio

1. Definir revisión exacta de código, migración, roles y modelo. Identificar tenant, autorización, proyección y frontera de servicio.
2. Construir fixtures con ids repetidos y recurso exclusivo B, operaciones positivas y negativas. No usar datos privados ni conectar a instancias de cliente.
3. Ejecutar regresión local. Capturar sólo estado, conteos, resultados categóricos y versión del motor. En el complemento nativo, ejecutar tres scripts revisados en clúster propio temporal, verificar todos los marcadores y ausencia de errores.
4. En staging autorizado, verificar roles LOGIN reales y permisos efectivos, RLS, conexión privada TLS con identidad, limpieza de pool, auditoría, concurrencia PG y recuperación. No tratar capturas de configuración como sustituto de operación.
5. Registrar artefacto/revisión, fecha, responsable, resultado, limitaciones y casos pendientes. Ante defecto, corregir y repetir controles afectados y regresión. No relajar controles para obtener verde.

Matriz mínima de casos para un proyecto real: actor A accede a A; A no accede a B; B conserva fila después de modificación A; lector no escribe; usuario revocado no ejecuta job; ausencia de contexto deniega; fila con tenant inconsistente se rechaza; conflicto versión no duplica firma; rollback elimina modificaciones parciales; exportación y RAG conservan ámbito; restore conserva datos/constraints/grants; vista no añade datos. Incluir propietarios, roles de reporte y migración, permisos PUBLIC, rutas directas/ORM y casos de tenant nulo.

El desafío final es redactar un informe de revisión: separar hechos, hipótesis y pruebas pendientes. No afirmar que una política RLS es correcta sin probarla con la cuenta runtime real, ni que copia válida implica PITR. Los casos de Python son oráculos locales; el laboratorio PostgreSQL es un complemento preparado, no ejecutado en esta edición. Dejas constancia del mecanismo, el resultado, el alcance y el siguiente control.

## Referencias

R293, R300, R304, R308, R322; consultar [fuentes primarias y versiones](../../docs/referencias.md).
