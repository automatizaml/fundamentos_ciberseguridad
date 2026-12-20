# 15. Dependencias, impacto de cambio y continuidad de negocio

## Objetivos

Construir grafo de dependencias de servicio, estimar qué consumidores requieren revisión ante un cambio, distinguir relación declarada y disponibilidad, preparar continuidad. No se generan rutas de intrusión ni se interactúa con nodos reales.

## 1. Grafo orientado a operación

Sea G=(V,E), nodos son servicios/recursos de negocio y arista (consumidor,proveedor) declara que el consumidor necesita algún contrato del proveedor. Tipo de dependencia: ejecución síncrona, cola asíncrona, identidad, datos, backup, DNS, certificado, almacenamiento, canal de notificación, pipeline o proveedor externo. La arista contiene clase de datos, version, dueño de interfaz, horizonte, criticidad, semántica de fallos y fuente. No todas tienen mismo efecto: autenticación puede ser requisito para solicitudes nuevas, caché degradada puede permitir lectura temporal, fallback podría depender de política. El grafo de aula es solo relación declarada, sin probabilidades ni disponibilidad.

```mermaid
flowchart TD
 P[Portal documental] --> A[API]
 A --> D[Base de datos]
 A --> O[Almacén]
 A --> Q[Cola]
 Q --> E[Notificaciones ficticias]
 A --> L[Registro]
```

Si se modifica BD, API y Portal deben ser revisados; si se modifica notificaciones, quizá solo procesos asíncronos, según tipo. No afirmar que todos se caerán: dependencia puede tener redundancia o degradación. El analista decide pruebas y comunica a dueños antes de cambio. El propósito es cambio/continuidad, no encontrar rutas de acceso.

## 2. Cálculo reproducible

[dependencias.py](codigo/dependencias.py) recibe nodos (id, dueño, esencial) y aristas consumidor→proveedor. Construye índice inverso prov→consumidores. Desde un nodo que cambia, recorre inverso con conjunto visitados: si grafo tiene ciclo, no repite nodos; excluye el nodo de origen de consumidores. Reporta IDs y dueños de consumidores que requieren revisión y aquellos declarados esenciales. Complejidad de recorrido O(V+E) para grafo representado, más ordenación de salida. No calcula rutas de ataque ni propone movimientos de red.

Ejemplo portal→api, api→bd. Cambio bd: consumidores api,portal, esenciales ambos, dueño app. Cambio api: consumidor portal. Si portal y api se referencian en ciclo, el conjunto visitado evita recorrido infinito; revisar acoplamiento y arranques. Arista con extremo no inventariado rechazada: no crear automáticamente activo desconocido fuera de alcance. El nodo cambiado tiene dueño propio, que debe incluirse separadamente en coordinación; el resultado del script lista dueños consumidores.

## 3. De dependencia a prueba de continuidad

Para cada dependencia, identificar contrato esperado y estado de error, test de funcionamiento legítimo, protocolo de rollback, dependencias de retorno/actualización, datos y versión. En cambio de IP o certificado, identificar clientes y política de identidad; no cambiar DNS hasta que responsabilidades y validación estén acordadas. En cambio de versión de BD, plan de migración/reversión de esquema con respaldo y restauración probada (otros módulos). Un backup válido exige prueba de recuperación, no solo existencia de archivo. No ejecutar interrupciones reales aquí.

RTO es objetivo de tiempo de recuperación y RPO de punto de datos recuperable; no inferirlos de la duración de snapshot. Los objetivos pueden diferir por proceso. Si varios servicios comparten proveedor, impacto potencial transversal, pero cuantificación requiere capacidad, failover, contratos y ensayos. Inventario de proveedor y dependencia de dato no otorga permiso de inspeccionarlo. Registrar exclusión y camino de escalamiento.

## 4. Ejemplo de orden documental

Cambio aprobado de certificado del proxy: owner proxy, consumidor portal/API según arquitectura, registro de nombre y fecha. Verificar metadata antes/después, preservar versión, revisar prueba TLS propia y funcionalidades positivas. Cambio de imagen app: identificar dependencias de datos, contrato HTTP/colas, versión de configuración y SBOM, pruebas de regresión. Cambio de regla perimetral: mantenimiento de flujos permitidos y denegación de no aprobados, evidence del control de red. Estos son procedimientos de planificación; no se ejecutan acciones de infraestructura del curso.

## 5. Cobertura de dependencias

Relación ausente puede significar documentación incompleta. Un servicio que no recibe conexiones puede consumir colas o tarea programada; incorporar flujos asíncronos. No usar solo conexiones observadas para deducir dependencias: muchas son eventuales o fallback. Fuente de metadatos y revisión de dueños pueden revelar relaciones no observadas en una ventana. Mantener fecha y responsabilidad.

**Práctica:** [Laboratorio N](laboratorios/N-dependencias.md). Revisa consumidores y ciclos; compara con [plantilla](plantillas/06-dependencias.csv). **Fuentes:** R206, R199, R192. [Siguiente](16-deriva.md).
