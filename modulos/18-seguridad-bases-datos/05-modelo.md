# 18.05 — Diseño multitenant: claves, modelos, fronteras y autoridad

[Índice](README.md) · [Laboratorio E](laboratorios/E-modelo.md) · [Código](codigo/modelo.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio E.

## Tres diseños de aislamiento

| Estrategia | Fortalezas | Costos y límites |
|---|---|---|
| Base compartida, tablas compartidas | Economías de escala, migración uniforme, analítica simple dentro de alcance | Una mala política o consulta puede impactar varias empresas; restauración selectiva difícil |
| Schema por empresa | Separación de nombres y permisos; ciertas operaciones selectivas más directas | search_path y ownership delicados; muchas migraciones y conexiones; un mismo servidor/administrador |
| Base o clúster separado | Frontera operativa más fuerte, personalización y restauración por unidad | Mayor costo, versiones, observabilidad, rotación y automatización; operador/kernel pueden ser comunes |

No hay diseño universalmente superior. Seleccionar según clasificación, requisitos contractuales, RPO/RTO, volumen, exposición, presupuesto y radio de impacto. Es posible combinar: clientes pequeños en tablas compartidas con RLS, clientes de alto requisito en clúster dedicado. Los cambios de modalidad necesitan un plan: identificadores, llaves, copias, consistencia, cutover, trazabilidad y revocación de credenciales anteriores.

En tablas compartidas, tenant_id debe formar parte de las entidades de negocio y, cuando el identificador sólo es único en la empresa, de la clave primaria. Para hijos, una FK compuesta (tenant_id, parent_id) garantiza pertenencia referencial. Si se usa id global UUID, una restricción UNIQUE(tenant_id,id) puede permitir la FK compuesta aunque id ya sea PK. Evitar confiar sólo en la asociación de ORM. La base debe impedir estados imposibles aun cuando exista otro escritor autorizado.

El esquema SQLite de aula tiene tenant, documento, fragmento, evento. A y B pueden tener id 1. B tiene id 4 exclusivo. Las tablas SQLite se declaran STRICT (SQLite 3.37+), que reduce incoherencias de tipo pero aún admite conversiones sin pérdida; validar tipos de entrada en la aplicación. La PK y FK compuestas son comprobaciones reales; SQLite no ofrece roles ni RLS de PostgreSQL. La relación con documento es la base de un diseño Firmatraza; fragmento representa un resultado RAG con el mismo ámbito que su origen. El estado y versión sirven a transición de firma lógica, no a firma criptográfica.

```mermaid
erDiagram
 TENANT ||--o{ DOCUMENTO : tiene
 DOCUMENTO ||--o{ FRAGMENTO : contiene
 DOCUMENTO ||--o{ EVENTO : registra
 DOCUMENTO {
  string tenant PK
  int id PK
  string estado
  int version
 }
 FRAGMENTO {
  string tenant PK_FK
  int documento_id PK_FK
  int id PK
 }
```

Revisa también objetos fuera de la DB: PDF, miniaturas, vectores, índices, caché, exportaciones, backups, colas y logs. La separación relacional no protege un bucket con permisos globales ni una caché cuya clave omite tenant. El propósito de clasificar no es sólo inventariar, sino asignar controles en cada copia.

**Meta de diseño:** toda relación con datos de cliente tiene autoridad, clave, finalidad y política explícita; no depender de que la interfaz o los nombres oculten registros.

## Referencias

R299, R300, R301; consultar [fuentes primarias y versiones](../../docs/referencias.md).
