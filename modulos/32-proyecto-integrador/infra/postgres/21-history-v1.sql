-- Extensión opt-in, ejecución offline sólo en clúster de aula fresco autorizado.
-- NO cambia el contrato de base PG 9. No usar con migración de particiones concurrente.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL ROLE lab32_owner;
SET LOCAL search_path=lab32,pg_catalog;
DO $$ BEGIN
 IF (SELECT array_agg(version ORDER BY version) FROM schema_migrations) IS DISTINCT FROM ARRAY[1,2,3,4,5,6,7,8,9]
 OR (SELECT status FROM system_state WHERE id=1) IS DISTINCT FROM 'LAB_READY'
 THEN RAISE EXCEPTION 'history gate'; END IF;
END $$;
LOCK TABLE siem_events IN ACCESS EXCLUSIVE MODE;
CREATE TABLE history_schema(version INTEGER PRIMARY KEY CHECK(version=1));
INSERT INTO history_schema VALUES(1);
CREATE TABLE history_policy(tenant TEXT PRIMARY KEY REFERENCES tenants(id),
 revision INTEGER NOT NULL CHECK(revision>=1),hot_seconds INTEGER NOT NULL CHECK(hot_seconds BETWEEN 900 AND 86400),
 hot_limit INTEGER NOT NULL CHECK(hot_limit BETWEEN 128 AND 2000),activation_cursor BIGINT NOT NULL CHECK(activation_cursor>=0),
 prior_pruned BIGINT NOT NULL CHECK(prior_pruned>=0),captured INTEGER NOT NULL DEFAULT 0 CHECK(captured BETWEEN 0 AND 100000));
CREATE TABLE history_batch(tenant TEXT NOT NULL REFERENCES history_policy(tenant),batch_id TEXT NOT NULL,
 state TEXT NOT NULL CHECK(state IN ('pending','committed')),row_count INTEGER NOT NULL CHECK(row_count BETWEEN 1 AND 128),
 raw_bytes INTEGER NOT NULL CHECK(raw_bytes BETWEEN 1 AND 1048576),created BIGINT NOT NULL,committed BIGINT,
 cipher_sha TEXT,cipher_bytes INTEGER,tag TEXT NOT NULL,PRIMARY KEY(tenant,batch_id),
 CHECK((state='pending' AND committed IS NULL AND cipher_sha IS NULL AND cipher_bytes IS NULL) OR
 (state='committed' AND committed IS NOT NULL AND cipher_sha IS NOT NULL AND cipher_bytes BETWEEN 35 AND 1049600)));
CREATE UNIQUE INDEX history_one_pending ON history_batch(tenant) WHERE state='pending';
CREATE TABLE history_outbox(tenant TEXT NOT NULL REFERENCES history_policy(tenant),event_no BIGINT NOT NULL,
 asset TEXT NOT NULL,generation TEXT NOT NULL,batch_seq BIGINT NOT NULL,offset_no INTEGER NOT NULL,
 source TEXT NOT NULL,code TEXT NOT NULL,category TEXT NOT NULL,severity TEXT NOT NULL,count INTEGER NOT NULL,
 observed BIGINT NOT NULL,received BIGINT NOT NULL,processed BIGINT NOT NULL,tag TEXT NOT NULL,
 mode TEXT NOT NULL CHECK(mode='synthetic'),batch_id TEXT,
 PRIMARY KEY(tenant,event_no),FOREIGN KEY(tenant,batch_id) REFERENCES history_batch(tenant,batch_id));
CREATE INDEX history_outbox_batch ON history_outbox(tenant,batch_id,event_no);
CREATE TABLE history_index(tenant TEXT NOT NULL,event_no BIGINT NOT NULL,asset TEXT NOT NULL,
 source TEXT NOT NULL,code TEXT NOT NULL,received BIGINT NOT NULL,batch_id TEXT NOT NULL,
 PRIMARY KEY(tenant,event_no),FOREIGN KEY(tenant,batch_id) REFERENCES history_batch(tenant,batch_id));
CREATE INDEX history_index_filter ON history_index(tenant,source,code,received,event_no);
CREATE INDEX history_index_batch ON history_index(tenant,batch_id,event_no);
REVOKE ALL ON history_schema,history_policy,history_batch,history_outbox,history_index FROM PUBLIC;
GRANT SELECT ON history_schema,history_policy,history_batch,history_outbox,history_index TO lab32_app,lab32_worker;
GRANT INSERT ON history_policy TO lab32_app;
GRANT UPDATE(revision,hot_seconds,hot_limit,captured) ON history_policy TO lab32_app;
GRANT UPDATE(captured) ON history_policy TO lab32_worker;
GRANT INSERT ON history_outbox TO lab32_app,lab32_worker;
GRANT UPDATE(batch_id),DELETE ON history_outbox TO lab32_worker;
GRANT INSERT,UPDATE(state,committed,cipher_sha,cipher_bytes,tag) ON history_batch TO lab32_worker;
GRANT INSERT ON history_index TO lab32_worker;
DO $$
DECLARE tab text;
BEGIN
 FOREACH tab IN ARRAY ARRAY['history_policy','history_batch','history_outbox','history_index'] LOOP
  EXECUTE format('ALTER TABLE %I ENABLE ROW LEVEL SECURITY',tab);
  EXECUTE format('ALTER TABLE %I FORCE ROW LEVEL SECURITY',tab);
  EXECUTE format('CREATE POLICY history_tenant ON %I TO lab32_app,lab32_worker USING (tenant=nullif(current_setting(''lab32.tenant'',true),'''')) WITH CHECK (tenant=nullif(current_setting(''lab32.tenant'',true),''''))',tab);
 END LOOP;
END $$;
CREATE FUNCTION history_guard_insert() RETURNS trigger LANGUAGE plpgsql SET search_path=pg_catalog,lab32 AS $$
BEGIN
 IF NEW.mode<>'synthetic' AND EXISTS(SELECT FROM lab32.history_policy WHERE tenant=NEW.tenant) THEN RAISE EXCEPTION 'history synthetic only'; END IF;
 RETURN NEW;
END $$;
CREATE FUNCTION history_capture_delete() RETURNS trigger LANGUAGE plpgsql SET search_path=pg_catalog,lab32 AS $$
DECLARE capacity integer;
BEGIN
 SELECT captured INTO capacity FROM lab32.history_policy WHERE tenant=OLD.tenant FOR UPDATE;
 IF NOT FOUND THEN RETURN OLD; END IF;
 IF OLD.mode<>'synthetic' OR capacity>=100000 OR (SELECT count(*) FROM lab32.history_outbox WHERE tenant=OLD.tenant)>=4096
 THEN RAISE EXCEPTION 'history capacity or scope HOLD' USING ERRCODE='23514'; END IF;
 INSERT INTO lab32.history_outbox(tenant,event_no,asset,generation,batch_seq,offset_no,source,code,category,severity,count,observed,received,processed,tag,mode)
 VALUES(OLD.tenant,OLD.event_no,OLD.asset,OLD.generation,OLD.batch_seq,OLD.offset_no,OLD.source,OLD.code,OLD.category,OLD.severity,OLD.count,OLD.observed,OLD.received,OLD.processed,OLD.tag,OLD.mode);
 UPDATE lab32.history_policy SET captured=captured+1 WHERE tenant=OLD.tenant;
 RETURN OLD;
END $$;
REVOKE ALL ON FUNCTION history_guard_insert(),history_capture_delete() FROM PUBLIC;
CREATE TRIGGER history_mode_guard BEFORE INSERT ON siem_events FOR EACH ROW EXECUTE FUNCTION history_guard_insert();
CREATE TRIGGER history_capture BEFORE DELETE ON siem_events FOR EACH ROW EXECUTE FUNCTION history_capture_delete();
COMMIT;
