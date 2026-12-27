"""Migraciones SQLite explícitas y transaccionales: v1 -> v2 -> v3 -> v4 -> v5 -> v6 -> v7 -> v8."""
from .db import Database

EXPECTED=(1,2,3,4,5,6,7,8)
EXPECTED_PG=EXPECTED+(9,)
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

V4_TABLES=V3_TABLES|ASSET_TABLES
SOC_TABLES={"soc_policy","soc_incidents","soc_events","soc_overflow"}
SOC_SQL=(
"""CREATE TABLE soc_policy(tenant TEXT PRIMARY KEY REFERENCES tenants(id),revision INTEGER NOT NULL CHECK(revision>=1),config TEXT NOT NULL)""",
"""CREATE TABLE soc_incidents(tenant TEXT NOT NULL,id TEXT NOT NULL,asset TEXT NOT NULL,rule TEXT NOT NULL,
 workflow TEXT NOT NULL CHECK(workflow IN ('open','acknowledged','investigating','resolved')),
 signal TEXT NOT NULL CHECK(signal IN ('present','clear','unknown','inactive')),
 severity TEXT NOT NULL CHECK(severity IN ('info','warning','critical')),peak TEXT NOT NULL CHECK(peak IN ('info','warning','critical')),
 owner TEXT,revision INTEGER NOT NULL CHECK(revision>=1),opened_at INTEGER NOT NULL,updated_at INTEGER NOT NULL,
 last_seen INTEGER NOT NULL,last_sample INTEGER NOT NULL CHECK(last_sample>=0),occurrences INTEGER NOT NULL CHECK(occurrences>=1),
 event_index INTEGER NOT NULL CHECK(event_index>=0),first_evidence TEXT NOT NULL,last_evidence TEXT NOT NULL,
 first_tag TEXT NOT NULL,last_tag TEXT NOT NULL,
 resolved_at INTEGER,resolution TEXT CHECK(resolution IN ('recovered','retired')),
 PRIMARY KEY(tenant,id),FOREIGN KEY(tenant,asset) REFERENCES assets(tenant,id),FOREIGN KEY(tenant,owner) REFERENCES users(tenant,id),
 CHECK((workflow='resolved' AND resolved_at IS NOT NULL AND resolution IS NOT NULL)
 OR (workflow<>'resolved' AND resolved_at IS NULL AND resolution IS NULL)))""",
"""CREATE UNIQUE INDEX idx_soc_active ON soc_incidents(tenant,asset,rule) WHERE workflow<>'resolved'""",
"""CREATE INDEX idx_soc_owner ON soc_incidents(tenant,owner,workflow)""",
"""CREATE TABLE soc_events(tenant TEXT NOT NULL,incident TEXT NOT NULL,event_no INTEGER NOT NULL,stamp INTEGER NOT NULL,
 actor TEXT NOT NULL,kind TEXT NOT NULL,details TEXT NOT NULL,tag TEXT NOT NULL,PRIMARY KEY(tenant,incident,event_no),
 FOREIGN KEY(tenant,incident) REFERENCES soc_incidents(tenant,id))""",
"""CREATE TABLE soc_overflow(tenant TEXT PRIMARY KEY REFERENCES tenants(id),n INTEGER NOT NULL CHECK(n>=0),last_seen INTEGER NOT NULL)""",
)

V5_TABLES=V4_TABLES|SOC_TABLES
SIEM_TABLES={"siem_stream","siem_queue","siem_events","siem_stats"}
SIEM_SQL=(
"""CREATE TABLE siem_stream(tenant TEXT NOT NULL,asset TEXT NOT NULL,generation TEXT NOT NULL,last_seq INTEGER NOT NULL,
 last_digest TEXT NOT NULL,last_received INTEGER NOT NULL,PRIMARY KEY(tenant,asset),FOREIGN KEY(tenant,asset) REFERENCES assets(tenant,id))""",
"""CREATE TABLE siem_queue(tenant TEXT NOT NULL,asset TEXT NOT NULL,generation TEXT NOT NULL,sequence INTEGER NOT NULL,
 received INTEGER NOT NULL,payload TEXT NOT NULL,tag TEXT NOT NULL,state TEXT NOT NULL CHECK(state IN ('pending','held')),reason TEXT,
 PRIMARY KEY(tenant,asset,generation,sequence),FOREIGN KEY(tenant,asset) REFERENCES assets(tenant,id))""",
"""CREATE INDEX idx_siem_queue ON siem_queue(tenant,state,received,asset,generation,sequence)""",
"""CREATE TABLE siem_events(tenant TEXT NOT NULL,event_no INTEGER NOT NULL,asset TEXT NOT NULL,generation TEXT NOT NULL,
 batch_seq INTEGER NOT NULL,offset_no INTEGER NOT NULL,source TEXT NOT NULL,code TEXT NOT NULL,category TEXT NOT NULL,severity TEXT NOT NULL,
 count INTEGER NOT NULL CHECK(count>=1 AND count<=100),observed INTEGER NOT NULL,received INTEGER NOT NULL,processed INTEGER NOT NULL,tag TEXT NOT NULL,
 PRIMARY KEY(tenant,event_no),UNIQUE(tenant,asset,generation,batch_seq,offset_no),FOREIGN KEY(tenant,asset) REFERENCES assets(tenant,id))""",
"""CREATE INDEX idx_siem_window ON siem_events(tenant,asset,generation,received)""",
"""CREATE INDEX idx_siem_search ON siem_events(tenant,source,code,event_no)""",
"""CREATE INDEX idx_siem_retention ON siem_events(tenant,received)""",
"""CREATE TABLE siem_stats(tenant TEXT PRIMARY KEY REFERENCES tenants(id),event_cursor INTEGER NOT NULL DEFAULT 0 CHECK(event_cursor>=0),
 processed_batches INTEGER NOT NULL DEFAULT 0,processed_events INTEGER NOT NULL DEFAULT 0,pruned INTEGER NOT NULL DEFAULT 0,
 last_tick INTEGER,gap_until INTEGER NOT NULL DEFAULT 0)""",
)

V6_TABLES=V5_TABLES|SIEM_TABLES
ORIGIN_SQL=(
"ALTER TABLE siem_stream ADD COLUMN mode TEXT NOT NULL DEFAULT 'synthetic' CHECK(mode IN ('synthetic','local_vm'))",
"ALTER TABLE siem_events ADD COLUMN mode TEXT NOT NULL DEFAULT 'synthetic' CHECK(mode IN ('synthetic','local_vm'))",
"CREATE INDEX idx_siem_mode ON siem_events(tenant,mode,event_no)",
)

V7_TABLES=V6_TABLES
RUNTIME_TABLES={"siem_runtime","siem_collector_report"}
RUNTIME_SQL=(
"""CREATE TABLE siem_runtime(tenant TEXT PRIMARY KEY REFERENCES tenants(id),
 next_due INTEGER NOT NULL DEFAULT 0 CHECK(next_due>=0),last_attempt INTEGER,last_success INTEGER,last_failure INTEGER,
 failure_streak INTEGER NOT NULL DEFAULT 0 CHECK(failure_streak>=0),last_error TEXT CHECK(last_error IN ('integrity','processing')),
 cycles INTEGER NOT NULL DEFAULT 0 CHECK(cycles>=0),failures INTEGER NOT NULL DEFAULT 0 CHECK(failures>=0),
 last_duration_ms INTEGER NOT NULL DEFAULT 0 CHECK(last_duration_ms>=0))""",
"""CREATE TABLE siem_collector_report(tenant TEXT NOT NULL,asset TEXT NOT NULL,generation TEXT NOT NULL,sequence INTEGER NOT NULL,
 received INTEGER NOT NULL,observed INTEGER NOT NULL,payload TEXT NOT NULL,tag TEXT NOT NULL,PRIMARY KEY(tenant,asset),
 FOREIGN KEY(tenant,asset) REFERENCES assets(tenant,id))""",
)

def assert_schema(c):
    versions=tuple(r["version"] for r in c.all("SELECT version FROM schema_migrations ORDER BY version"))
    if versions!=(EXPECTED_PG if c.pg else EXPECTED): raise ValueError("versión de esquema incompatible; revisar migraciones")
    c.execute("SELECT revision FROM users WHERE 1=0")
    c.execute("SELECT last_step FROM mfa_active WHERE 1=0")
    c.execute("SELECT expires FROM mfa_pending WHERE 1=0")
    c.execute("SELECT digest FROM mfa_recovery WHERE 1=0")
    c.execute("SELECT sample_index FROM assets WHERE 1=0")
    c.execute("SELECT last_seq FROM agent_credentials WHERE 1=0")
    c.execute("SELECT sample_no FROM agent_samples WHERE 1=0")
    c.execute("SELECT revision FROM soc_policy WHERE 1=0")
    c.execute("SELECT event_index FROM soc_incidents WHERE 1=0")
    c.execute("SELECT event_no FROM soc_events WHERE 1=0")
    c.execute("SELECT n FROM soc_overflow WHERE 1=0")
    c.execute("SELECT last_seq,mode FROM siem_stream WHERE 1=0")
    c.execute("SELECT state FROM siem_queue WHERE 1=0")
    c.execute("SELECT event_no,mode FROM siem_events WHERE 1=0")
    c.execute("SELECT event_cursor FROM siem_stats WHERE 1=0")
    c.execute("SELECT next_due FROM siem_runtime WHERE 1=0")
    c.execute("SELECT payload FROM siem_collector_report WHERE 1=0")
    if c.pg:c.execute("SELECT event_no,received FROM siem_event_keys WHERE 1=0")

def migrate_sqlite(path):
    db=Database(sqlite_path=path)
    with db.tx(True) as c:
        tables={r["name"] for r in c.all("SELECT name FROM sqlite_master WHERE type='table'")}
        if "schema_migrations" in tables:
            versions=tuple(r["version"] for r in c.all("SELECT version FROM schema_migrations ORDER BY version"))
            if versions==EXPECTED:
                assert_schema(c)
                return {"version":8,"changed":False}
            if (versions,tables) not in [((1,2),V2_TABLES),((1,2,3),V3_TABLES),((1,2,3,4),V4_TABLES),((1,2,3,4,5),V5_TABLES),((1,2,3,4,5,6),V6_TABLES),((1,2,3,4,5,6,7),V7_TABLES)]:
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
        if len(versions)<3:
            for sql in MFA_SQL: c.execute(sql)
            c.execute("INSERT INTO schema_migrations(version) VALUES(3)")
        if len(versions)<4:
            for sql in ASSET_SQL: c.execute(sql)
            c.execute("INSERT INTO schema_migrations(version) VALUES(4)")
        if len(versions)<5:
            for sql in SOC_SQL: c.execute(sql)
            c.execute("INSERT INTO schema_migrations(version) VALUES(5)")
        if len(versions)<6:
            for sql in SIEM_SQL: c.execute(sql)
            c.execute("INSERT INTO schema_migrations(version) VALUES(6)")
        if len(versions)<7:
            for sql in ORIGIN_SQL: c.execute(sql)
            c.execute("INSERT INTO schema_migrations(version) VALUES(7)")
        for sql in RUNTIME_SQL: c.execute(sql)
        c.execute("INSERT INTO schema_migrations(version) VALUES(8)")
        assert_schema(c)
        return {"version":8,"changed":True}
