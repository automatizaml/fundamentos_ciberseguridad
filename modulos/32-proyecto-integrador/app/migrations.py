"""Migraciones SQLite explícitas y transaccionales: v1 -> v2 -> v3 -> v4."""
from .db import Database

EXPECTED=(1,2,3,4)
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

V3_TABLES=V2_TABLES|MFA_TABLES
ASSET_TABLES={"assets","agent_credentials","agent_samples"}
ASSET_SQL=(
"""CREATE TABLE assets(tenant TEXT NOT NULL,id TEXT NOT NULL,label TEXT NOT NULL,
 enabled INTEGER NOT NULL CHECK(enabled IN (0,1)),revision INTEGER NOT NULL CHECK(revision>=1),
 created INTEGER NOT NULL,sample_index INTEGER NOT NULL DEFAULT 0 CHECK(sample_index>=0),
 PRIMARY KEY(tenant,id), FOREIGN KEY(tenant) REFERENCES tenants(id))""",
"""CREATE TABLE agent_credentials(token_hash TEXT PRIMARY KEY,tenant TEXT NOT NULL,asset TEXT NOT NULL,
 generation TEXT NOT NULL,last_seq INTEGER NOT NULL DEFAULT 0,last_digest TEXT NOT NULL DEFAULT '',
 last_received INTEGER NOT NULL DEFAULT 0,UNIQUE(tenant,asset),
 FOREIGN KEY(tenant,asset) REFERENCES assets(tenant,id))""",
"""CREATE TABLE agent_samples(tenant TEXT NOT NULL,asset TEXT NOT NULL,sample_no INTEGER NOT NULL,
 generation TEXT NOT NULL,sequence INTEGER NOT NULL,received INTEGER NOT NULL,payload TEXT NOT NULL,
 PRIMARY KEY(tenant,asset,sample_no),FOREIGN KEY(tenant,asset) REFERENCES assets(tenant,id))""",
)

def assert_schema(c):
    versions=tuple(r["version"] for r in c.all("SELECT version FROM schema_migrations ORDER BY version"))
    if versions!=EXPECTED: raise ValueError("versión de esquema incompatible; revisar migraciones")
    c.execute("SELECT revision FROM users WHERE 1=0")
    c.execute("SELECT last_step FROM mfa_active WHERE 1=0")
    c.execute("SELECT expires FROM mfa_pending WHERE 1=0")
    c.execute("SELECT digest FROM mfa_recovery WHERE 1=0")
    c.execute("SELECT sample_index FROM assets WHERE 1=0")
    c.execute("SELECT last_seq FROM agent_credentials WHERE 1=0")
    c.execute("SELECT sample_no FROM agent_samples WHERE 1=0")

def migrate_sqlite(path):
    db=Database(sqlite_path=path)
    with db.tx(True) as c:
        tables={r["name"] for r in c.all("SELECT name FROM sqlite_master WHERE type='table'")}
        if "schema_migrations" in tables:
            versions=tuple(r["version"] for r in c.all("SELECT version FROM schema_migrations ORDER BY version"))
            if versions==EXPECTED:
                assert_schema(c)
                return {"version":4,"changed":False}
            if (versions,tables) not in [((1,2),V2_TABLES),((1,2,3),V3_TABLES)]:
                raise ValueError("esquema previo desconocido")
            c.execute("SELECT revision FROM users WHERE 1=0")
        else:
            versions=(1,)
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
        if versions!=(1,2,3):
            for sql in MFA_SQL: c.execute(sql)
            c.execute("INSERT INTO schema_migrations(version) VALUES(3)")
        for sql in ASSET_SQL: c.execute(sql)
        c.execute("INSERT INTO schema_migrations(version) VALUES(4)")
        assert_schema(c)
        return {"version":4,"changed":True}
