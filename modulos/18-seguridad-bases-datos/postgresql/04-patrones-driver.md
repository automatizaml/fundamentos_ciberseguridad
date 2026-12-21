# Patrones para integrar PostgreSQL con psycopg 3 y SQLAlchemy 2

[Índice](../README.md) · [ORM](../14-orm.md) · [Pool](../09-pool.md)

Referencias de implementación **no ejecutadas ni conectadas a una base**. Los snippets son contratos ilustrativos para adaptar a tu propio sistema después de autenticar, autorizar, configurar roles y probar RLS en staging. No incluyen DSN, credenciales, arranque de servidores ni instrucciones de despliegue. PostgreSQL 17, API clásica psycopg 3 (documentación consultada 3.4 dev, se usa sólo la interfaz estable de 3.x), SQLAlchemy 2.0. No copiar como capa de autenticación: tenant_validado debe provenir de un servidor de confianza.

## 1. Unidad de lectura

```python
def obtener(conn, tenant_validado, doc_id):
    # El llamador ya autorizó actor, finalidad y recurso.
    with conn.transaction():
        return conn.execute(
            "SELECT id, estado, version FROM app.documento "
            "WHERE tenant=%s AND id=%s",
            (tenant_validado, doc_id),
        ).fetchone()
```

Si se usa RLS por rol de tenant, la conexión debe estar autenticada como el rol correcto y no debe poder asumir los demás. Los valores siguen enlazados y el predicado explícito conserva claridad y ayuda al plan; RLS es una capa adicional. Si se usa un rol compartido y variable transaccional, establecer contexto **en la misma transacción y conexión**:

```python
def obtener_contexto(conn, tenant_validado, doc_id):
    with conn.transaction():
        conn.execute("SELECT set_config('app.tenant', %s, true)",
                     (tenant_validado,))
        return conn.execute(
            "SELECT id, estado, version FROM app.documento "
            "WHERE tenant=%s AND id=%s",
            (tenant_validado, doc_id),
        ).fetchone()
```

La política equivalente debe derivarse y revisarse en el esquema propio; no se confía en la variable contra SQL arbitrario del runtime. El contrato de conn es una conexión sin transacción previa ajena; con psycopg, transaction() anidado usa savepoint, que no constituye una transacción de petición independiente. Evitar hacer consultas de diagnóstico antes de iniciar la unidad de trabajo si esas consultas inician una transacción implícita. Cuando se usa pool, adquirir una conexión limpia por unidad; si se usa una capa de transacción externa, una sola capa debe ser dueña de commit/rollback. No conservar una conexión en objeto global compartido entre hilos o tareas.

## 2. Composición controlada

```python
from psycopg import sql
CAMPOS = {"estado": "estado", "id": "id"}
def listar(conn, tenant_validado, campo, limite):
    if campo not in CAMPOS or type(limite) is not int or not 1 <= limite <= 100:
        raise ValueError("opción no admitida")
    consulta = sql.SQL(
        "SELECT id, estado FROM app.documento "
        "WHERE tenant=%s ORDER BY {} ASC, id ASC LIMIT %s"
    ).format(sql.Identifier(CAMPOS[campo]))
    return conn.execute(consulta, (tenant_validado, limite)).fetchall()
```

El método recibe una conexión cuya transacción/ámbito controla el llamador. Identifier sólo cita el nombre seleccionado de la allowlist; no otorga privilegio. Los valores no se interpolan con format. Evitar .format() de Python normal para SQL; aquí sql.SQL.format() compone objetos SQL del driver. Para dirección elegir uno de fragmentos SQL fijos. Validar cardinalidad y respuesta.

## 3. Actualización de estado

```python
def confirmar_estado(conn, tenant_validado, doc_id, version):
    # Contrato previo: actor autorizado para transición. El ejemplo no firma bytes.
    with conn.transaction():
        row = conn.execute(
            "UPDATE app.documento SET estado='firmado', version=version+1 "
            "WHERE tenant=%s AND id=%s AND version=%s AND estado='borrador' "
            "RETURNING id, version",
            (tenant_validado, doc_id, version),
        ).fetchone()
        if row is None:
            return None
        conn.execute(
            "INSERT INTO app.evento (tenant,id,version,tipo) VALUES (%s,%s,%s,%s)",
            (tenant_validado, row[0], row[1], "firma"),
        )
        return {"id": row[0], "version": row[1]}
```

Requiere una transacción nueva. RETURNING ocurre antes de commit; el contexto del driver confirma al salir y si hay error no devuelve éxito; no emitir respuesta ni efecto externo hasta constatar el resultado. Usar outbox para notificación externa y clave idempotente cuando corresponda. Si se utiliza contexto GUC, ajustarlo dentro de esta misma transacción antes de UPDATE. Capturar excepciones fuera de la transacción, clasificar SQLSTATE y reintentar sólo bajo contrato idempotente. No usar datos de tenant elegido directamente por la petición.

## 4. SQLAlchemy 2.0

```python
from sqlalchemy import text
def obtener_resumen(session_factory, tenant_validado, doc_id):
    with session_factory.begin() as session:
        session.execute(
            text("SELECT set_config('app.tenant', :t, true)"),
            {"t": tenant_validado},
        )
        row = session.execute(
            text("SELECT id, estado FROM app.documento WHERE tenant=:t AND id=:i"),
            {"t": tenant_validado, "i": doc_id},
        ).mappings().one_or_none()
        return None if row is None else dict(row)
```

Este patrón usa sessionmaker y una sesión nueva por unidad de trabajo; set_config y SELECT se ejecutan en misma transacción. No reusar Session entre tareas ni devolver entidad lazy. Para ORM, usar expresiones select con bind; no concatenar el contenido de un filtro recibido. En FastAPI elegir cómo se integra sesión y autorización, asegurar cierre ante excepción, y que workers usan nueva unidad de trabajo. No se ha ejecutado SQLAlchemy aquí.

## 5. Matriz de validación requerida

- Roles de conexión propios, propiedad, grants efectivos, política USING/WITH CHECK y ausencia de bypass.
- Prueba A/B con id repetido, recurso exclusivo, actor revocado y ausencia de ámbito.
- Pool tamaño uno: alternar A/B, error, cancelación, rollback, nueva conexión; verificar estado de sesión.
- Pool múltiple, transacciones concurrentes, timeout, idempotencia, commit incierto.
- Retorno de DTO y ausencia de datos en logs, parámetros válidos/incorrectos y tipos.
- TLS verify-full, autenticación/rotación, copias y recuperación verificadas en staging controlado.

Un snippet revisado no valida esas propiedades. Referencias R296–R298, R304, R306–R308, R312.
