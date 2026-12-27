"""Migraciones SQLite explícitas y transaccionales: v1 -> v2 -> v3."""
from .db import Database

EXPECTED=(1,2,3)
BASE_TABLES={"tenants","users","sessions","attempts","docs","versions","intents",
             "audit","suppressions","system_state"}
V2_TABLES=BASE_TABLES|{"schema_migrations"}
MFA_TABLES={"mfa_active","mfa_pending","mfa_recovery"}
MFA_SQL=(
"""CREATE TABLE mfa_active(tenant TEXT NOT NULL,uid TEXT NOT NULL,enrollment TEXT NOT NULL,
 kid TEXT NOT NULL,nonce BLOB NOT NULL,ct BLOB NOT NULL,last_step INTEGER NOT NULL CHECK(last_step>=0),
 PRIMARY KEY(tenant,uid),FOREIGN KEY(tenant,uid) REFERENCES users(tenant,id))""",
"""CREATE TABLE mfa_pending(tenant TEXT NOT NULL,uid TEXT NOT NULL,enrollment TEXT NOT NULL,
 kid TEXT NOT NULL,nonce BLOB NOT NULL,ct BLOB NOT NULL,session_hash TEXT NOT NULL,expires INTEGER NOT NULL,
 PRIMARY KEY(tenant,uid),FOREIGN KEY(tenant,uid) REFERENCES users(tenant,id))""",
"""CREATE TABLE mfa_recovery(tenant TEXT NOT NULL,uid TEXT NOT NULL,digest TEXT NOT NULL,
 PRIMARY KEY(tenant,uid,digest),FOREIGN KEY(tenant,uid) REFERENCES mfa_active(tenant,uid))""",
)

def assert_schema(c):
    versions=tuple(r["version"] for r in c.all("SELECT version FROM schema_migrations ORDER BY version"))
    if versions!=EXPECTED: raise ValueError("versión de esquema incompatible; revisar migraciones")
    c.execute("SELECT revision FROM users WHERE 1=0")
    c.execute("SELECT last_step FROM mfa_active WHERE 1=0")
    c.execute("SELECT expires FROM mfa_pending WHERE 1=0")
    c.execute("SELECT digest FROM mfa_recovery WHERE 1=0")

def migrate_sqlite(path):
    db=Database(sqlite_path=path)
    with db.tx(True) as c:
        tables={r["name"] for r in c.all("SELECT name FROM sqlite_master WHERE type='table'")}
        if "schema_migrations" in tables:
            versions=tuple(r["version"] for r in c.all("SELECT version FROM schema_migrations ORDER BY version"))
            if versions==EXPECTED:
                assert_schema(c)
                return {"version":3,"changed":False}
            if versions!=(1,2) or tables!=V2_TABLES:
                raise ValueError("esquema previo desconocido")
            c.execute("SELECT revision FROM users WHERE 1=0")
        else:
            if tables!=BASE_TABLES: raise ValueError("esquema base desconocido")
            cols={r["name"] for r in c.all("PRAGMA table_info(users)")}
            if cols!={"id","tenant","login","password","role","enabled"}:
                raise ValueError("esquema de usuarios inesperado")
            if c.all("PRAGMA foreign_key_check"):
                raise ValueError("referencias inválidas; reparar antes de migrar")
            c.execute("ALTER TABLE users ADD COLUMN revision INTEGER NOT NULL DEFAULT 1 CHECK(revision>=1)")
            c.execute("CREATE INDEX idx_users_tenant ON users(tenant,login)")
            c.execute("CREATE INDEX idx_sessions_uid ON sessions(tenant,uid,revoked,expires)")
            c.execute("CREATE TABLE schema_migrations(version INTEGER PRIMARY KEY CHECK(version>0))")
            c.execute("INSERT INTO schema_migrations(version) VALUES(1),(2)")
        if c.all("PRAGMA foreign_key_check"):
            raise ValueError("referencias inválidas; reparar antes de migrar")
        for sql in MFA_SQL: c.execute(sql)
        c.execute("INSERT INTO schema_migrations(version) VALUES(3)")
        assert_schema(c)
        return {"version":3,"changed":True}
