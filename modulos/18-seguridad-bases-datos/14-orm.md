# 18.14 — ORM, FastAPI, SQLAlchemy, Odoo y consultas parametrizadas

[Índice](README.md) · [Laboratorio N](laboratorios/N-orm.md) · [Código](codigo/orm.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio N.

## ORM no equivale a autorización

Un ORM traduce expresiones y objetos a SQL; los valores habitualmente se enlazan por el driver en expresiones parametrizadas. Sin embargo, llamadas a SQL textual, selección de atributos por texto, nombres de tablas dinámicos, funciones personalizadas, métodos de ejecución directa y filtros construidos por concatenación pueden abandonar esa protección. Tampoco la generación correcta de SQL decide si el actor tiene derecho sobre la fila. Evitar endpoints que aceptan filtros ORM sin un esquema de campos y operadores permitidos.

En SQLAlchemy 2.0, una expresión de comparación con valor normal genera un bind; una expresión text con marcadores nombrados se ejecuta con diccionario de valores. El ejemplo siguiente se presenta como patrón de API, no se ejecutó con SQLAlchemy:

```python
from sqlalchemy import text
stmt = text("SELECT id, estado FROM app.documento WHERE tenant=:t AND id=:i")
rows = session.execute(stmt, {"t": tenant_validado, "i": doc_id}).mappings().all()
```

Para ORM, una consulta construida con select(Documento).where(Documento.tenant == tenant_validado, Documento.id == doc_id) es una posibilidad. Limitar columnas de respuesta; no devolver una entidad completa y confiar en serialización implícita. Evitar que lazy loading introduzca consultas después de cerrar la transacción o cambiar el contexto. Una Session tiene unidad de trabajo e identity map: no compartirla globalmente entre solicitudes concurrentes. El patrón por request crea sesión/transacción, resuelve autorización, aplica contexto, ejecuta, transforma DTO, commit/rollback y cierra. Un AsyncSession también necesita aislamiento por tarea.

FastAPI: una dependencia puede crear sesión de alcance pedido y otra resolver actor; no asumir que el tenant en path es confiable. En una operación de escritura, elegir claramente quién es dueño de la transacción y cuándo realiza commit. Si se devuelve respuesta antes del resultado del commit, se puede reportar éxito falso. Si el commit falla por conflicto, mapear respuesta y garantizar rollback. En trabajos de cola, no pasar la Session en la tarea; enviar identificadores de referencia y resolver contexto nuevamente.

Odoo tiene ORM, access control lists por modelo y record rules, combina reglas conforme a su semántica (globales intersectan, de grupo pueden ampliar dentro de las globales). Los multi-company rules requieren revisar compañía permitida, compañía activa, registros compartidos y relaciones; evitar uso indiscriminado de sudo(), que puede saltar controles de acceso ORM. Un SQL directo ejecutado contra Postgres no aplica automáticamente las reglas de registro Odoo; tampoco forzar RLS externamente sobre tablas de Odoo sin evaluar compatibilidad, actualizaciones, procesos internos y roles. Para conectores BI, preferir servicio/API o réplica/proyección delimitada y cuenta de lectura propia, con permisos mínimos y trazabilidad. El conector no debe usar credencial owner ni consultar tablas indiscriminadamente.

orm.py es un contrato real DB-API, no SQLAlchemy instalado ni Odoo. Comprueba lectura por id compuesto, no devuelve una fila B a Ana, reduce columnas y valida tipo. Para pruebas de una aplicación real, parametrizar matriz actor × tenant × acción × recurso × estado y recorrer tanto ORM como consultas directas y tareas. Un test que sólo llama un endpoint feliz no prueba el resto de los paths.

## Ejemplos de integración

[Patrones psycopg 3 y SQLAlchemy 2.0](postgresql/04-patrones-driver.md), sin ejecución.

## Referencias

R296, R297, R312, R313; consultar [fuentes primarias y versiones](../../docs/referencias.md).
