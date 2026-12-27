"""Extensión opt-in v1 de historia; no altera versión base SQLite 8 / PG 9."""
from .db import Database

OUTBOX_CAP=4096
HISTORY_CAP=100_000
BATCH_CAP=128
MIN_HOT=128
MAX_HOT=2000
MIN_SECONDS=900
MAX_SECONDS=86400
TENANTS=("lab-a","lab-b")
FIELDS=("tenant","event_no","asset","generation","batch_seq","offset_no","source","code","category","severity","count","observed","received","processed","tag","mode")
SQL=(
"""CREATE TABLE history_schema(version INTEGER PRIMARY KEY CHECK(version=1))""",
"""INSERT INTO history_schema VALUES(1)""",
"""CREATE TABLE history_policy(tenant TEXT PRIMARY KEY REFERENCES tenants(id),
 revision INTEGER NOT NULL CHECK(revision>=1),hot_seconds INTEGER NOT NULL CHECK(hot_seconds BETWEEN 900 AND 86400),
 hot_limit INTEGER NOT NULL CHECK(hot_limit BETWEEN 128 AND 2000),activation_cursor INTEGER NOT NULL CHECK(activation_cursor>=0),
 prior_pruned INTEGER NOT NULL CHECK(prior_pruned>=0),captured INTEGER NOT NULL DEFAULT 0 CHECK(captured BETWEEN 0 AND 100000))""",
"""CREATE TABLE history_batch(tenant TEXT NOT NULL REFERENCES history_policy(tenant),batch_id TEXT NOT NULL,
 state TEXT NOT NULL CHECK(state IN ('pending','committed')),row_count INTEGER NOT NULL CHECK(row_count BETWEEN 1 AND 128),
 raw_bytes INTEGER NOT NULL CHECK(raw_bytes BETWEEN 1 AND 1048576),created INTEGER NOT NULL,committed INTEGER,
 cipher_sha TEXT,cipher_bytes INTEGER,tag TEXT NOT NULL,PRIMARY KEY(tenant,batch_id),
 CHECK((state='pending' AND committed IS NULL AND cipher_sha IS NULL AND cipher_bytes IS NULL) OR
 (state='committed' AND committed IS NOT NULL AND cipher_sha IS NOT NULL AND cipher_bytes BETWEEN 35 AND 1049600)))""",
"""CREATE UNIQUE INDEX history_one_pending ON history_batch(tenant) WHERE state='pending'""",
"""CREATE TABLE history_outbox(tenant TEXT NOT NULL REFERENCES history_policy(tenant),event_no INTEGER NOT NULL,
 asset TEXT NOT NULL,generation TEXT NOT NULL,batch_seq INTEGER NOT NULL,offset_no INTEGER NOT NULL,
 source TEXT NOT NULL,code TEXT NOT NULL,category TEXT NOT NULL,severity TEXT NOT NULL,count INTEGER NOT NULL,
 observed INTEGER NOT NULL,received INTEGER NOT NULL,processed INTEGER NOT NULL,tag TEXT NOT NULL,
 mode TEXT NOT NULL CHECK(mode='synthetic'),batch_id TEXT,
 PRIMARY KEY(tenant,event_no),FOREIGN KEY(tenant,batch_id) REFERENCES history_batch(tenant,batch_id))""",
"""CREATE INDEX history_outbox_batch ON history_outbox(tenant,batch_id,event_no)""",
"""CREATE TABLE history_index(tenant TEXT NOT NULL,event_no INTEGER NOT NULL,asset TEXT NOT NULL,
 source TEXT NOT NULL,code TEXT NOT NULL,received INTEGER NOT NULL,batch_id TEXT NOT NULL,
 PRIMARY KEY(tenant,event_no),FOREIGN KEY(tenant,batch_id) REFERENCES history_batch(tenant,batch_id))""",
"""CREATE INDEX history_index_filter ON history_index(tenant,source,code,received,event_no)""",
"""CREATE INDEX history_index_batch ON history_index(tenant,batch_id,event_no)""",
"""CREATE TRIGGER history_mode_guard BEFORE INSERT ON siem_events
 WHEN NEW.mode<>'synthetic' AND EXISTS(SELECT 1 FROM history_policy WHERE tenant=NEW.tenant)
 BEGIN SELECT RAISE(ABORT,'history synthetic only'); END""",
"""CREATE TRIGGER history_capture BEFORE DELETE ON siem_events
 WHEN EXISTS(SELECT 1 FROM history_policy WHERE tenant=OLD.tenant)
 BEGIN
 SELECT CASE WHEN OLD.mode<>'synthetic' THEN RAISE(ABORT,'history synthetic only') END;
 SELECT CASE WHEN (SELECT count(*) FROM history_outbox WHERE tenant=OLD.tenant)>=4096
  OR (SELECT captured FROM history_policy WHERE tenant=OLD.tenant)>=100000 THEN RAISE(ABORT,'history capacity HOLD') END;
 INSERT INTO history_outbox(tenant,event_no,asset,generation,batch_seq,offset_no,source,code,category,severity,count,observed,received,processed,tag,mode)
 VALUES(OLD.tenant,OLD.event_no,OLD.asset,OLD.generation,OLD.batch_seq,OLD.offset_no,OLD.source,OLD.code,OLD.category,OLD.severity,OLD.count,OLD.observed,OLD.received,OLD.processed,OLD.tag,OLD.mode);
 UPDATE history_policy SET captured=captured+1 WHERE tenant=OLD.tenant;
 END""",
)

def present(c):
    if c.pg:
        found=c.one("SELECT to_regclass('lab32.history_schema') IS NOT NULL AS present")["present"]
    else:
        found=c.one("SELECT 1 AS n FROM sqlite_master WHERE type='table' AND name='history_schema'") is not None
    if not found:return False
    if tuple(r["version"] for r in c.all("SELECT version FROM history_schema"))!=(1,):
        raise ValueError("history extension version")
    return True

def install_sqlite(db):
    from .migrations import assert_schema
    if db.path is None:raise ValueError("SQLite only")
    with db.tx(True) as c:
        assert_schema(c)
        if c.one("SELECT status FROM system_state WHERE id=1")["status"]!="LAB_READY":raise ValueError("quarantine")
        if present(c):raise ValueError("history already installed")
        for sql in SQL:c.execute(sql)
        if not present(c):raise ValueError("history extension")
    return {"history_schema":1,"base_schema":8}

def policy(c,t):
    if not present(c):return None
    row=c.one("SELECT * FROM history_policy WHERE tenant=?",(t,))
    return dict(row) if row else None

def hot_limits(c,t,defaults=(MAX_SECONDS,MAX_HOT)):
    row=policy(c,t)
    return (row["hot_seconds"],row["hot_limit"]) if row else defaults
