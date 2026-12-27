"""Migración explícita, local y transaccional: v1 a v2. Nunca se aplica al arrancar."""
from .db import Database

EXPECTED=(1,2)
BASE_TABLES={"tenants","users","sessions","attempts","docs","versions","intents",
             "audit","suppressions","system_state"}

def assert_schema(c):
    versions=tuple(r["version"] for r in c.all("SELECT version FROM schema_migrations ORDER BY version"))
    if versions!=EXPECTED: raise ValueError("versión de esquema incompatible; revisar migraciones")
    # Detecta un ledger creado sin la columna que requiere la aplicación.
    c.execute("SELECT revision FROM users WHERE 1=0")

def migrate_sqlite(path):
    db=Database(sqlite_path=path)
    with db.tx(True) as c:
        tables={r["name"] for r in c.all("SELECT name FROM sqlite_master WHERE type='table'")}
        if "schema_migrations" in tables:
            assert_schema(c)
            return {"version":2,"changed":False}
        if tables!=BASE_TABLES:
            raise ValueError("esquema base desconocido")
        cols={r["name"] for r in c.all("PRAGMA table_info(users)")}
        if cols!={"id","tenant","login","password","role","enabled"}:
            raise ValueError("esquema de usuarios inesperado")
        if c.all("PRAGMA foreign_key_check"):
            raise ValueError("referencias inválidas; reparar antes de migrar")
        # DDL y ledger en la misma transacción; si falla, no queda versión parcial.
        c.execute("ALTER TABLE users ADD COLUMN revision INTEGER NOT NULL DEFAULT 1 CHECK(revision>=1)")
        c.execute("CREATE INDEX idx_users_tenant ON users(tenant,login)")
        c.execute("CREATE INDEX idx_sessions_uid ON sessions(tenant,uid,revoked,expires)")
        c.execute("CREATE TABLE schema_migrations(version INTEGER PRIMARY KEY CHECK(version>0))")
        c.execute("INSERT INTO schema_migrations(version) VALUES(1),(2)")
        assert_schema(c)
        return {"version":2,"changed":True}
