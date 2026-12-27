-- Candidato v5 -> v6, runtime detenido y backup verificado.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL ROLE lab32_owner;
SET LOCAL search_path=lab32,pg_catalog;
DO $$ BEGIN
 IF (SELECT array_agg(version ORDER BY version) FROM schema_migrations) IS DISTINCT FROM ARRAY[1,2,3,4,5]
 THEN RAISE EXCEPTION 'v5 expected'; END IF;
END $$;
CREATE TABLE siem_stream(tenant TEXT NOT NULL,asset TEXT NOT NULL,generation TEXT NOT NULL,last_seq BIGINT NOT NULL,
 last_digest TEXT NOT NULL,last_received BIGINT NOT NULL,PRIMARY KEY(tenant,asset),FOREIGN KEY(tenant,asset) REFERENCES assets(tenant,id));
CREATE TABLE siem_queue(tenant TEXT NOT NULL,asset TEXT NOT NULL,generation TEXT NOT NULL,sequence BIGINT NOT NULL,
 received BIGINT NOT NULL,payload TEXT NOT NULL,tag TEXT NOT NULL,state TEXT NOT NULL CHECK(state IN ('pending','held')),reason TEXT,
 PRIMARY KEY(tenant,asset,generation,sequence),FOREIGN KEY(tenant,asset) REFERENCES assets(tenant,id));
CREATE INDEX idx_siem_queue ON siem_queue(tenant,state,received,asset,generation,sequence);
CREATE TABLE siem_events(tenant TEXT NOT NULL,event_no BIGINT NOT NULL,asset TEXT NOT NULL,generation TEXT NOT NULL,
 batch_seq BIGINT NOT NULL,offset_no BIGINT NOT NULL,source TEXT NOT NULL,code TEXT NOT NULL,category TEXT NOT NULL,severity TEXT NOT NULL,
 count BIGINT NOT NULL CHECK(count>=1 AND count<=100),observed BIGINT NOT NULL,received BIGINT NOT NULL,processed BIGINT NOT NULL,tag TEXT NOT NULL,
 PRIMARY KEY(tenant,event_no),UNIQUE(tenant,asset,generation,batch_seq,offset_no),FOREIGN KEY(tenant,asset) REFERENCES assets(tenant,id));
CREATE INDEX idx_siem_window ON siem_events(tenant,asset,generation,received);
CREATE INDEX idx_siem_search ON siem_events(tenant,source,code,event_no);
CREATE INDEX idx_siem_retention ON siem_events(tenant,received);
CREATE TABLE siem_stats(tenant TEXT PRIMARY KEY REFERENCES tenants(id),event_cursor BIGINT NOT NULL DEFAULT 0 CHECK(event_cursor>=0),
 processed_batches BIGINT NOT NULL DEFAULT 0,processed_events BIGINT NOT NULL DEFAULT 0,pruned BIGINT NOT NULL DEFAULT 0,
 last_tick BIGINT,gap_until BIGINT NOT NULL DEFAULT 0);
REVOKE ALL ON siem_stream,siem_queue,siem_events,siem_stats FROM PUBLIC;
GRANT SELECT,INSERT,UPDATE ON siem_stream,siem_stats TO lab32_app;
GRANT SELECT,INSERT,UPDATE,DELETE ON siem_queue TO lab32_app;
GRANT SELECT,INSERT,DELETE ON siem_events TO lab32_app;
DO $$
DECLARE tbl text;
BEGIN
 FOREACH tbl IN ARRAY ARRAY['siem_stream','siem_queue','siem_events','siem_stats'] LOOP
  EXECUTE format('ALTER TABLE %I ENABLE ROW LEVEL SECURITY',tbl);
  EXECUTE format('ALTER TABLE %I FORCE ROW LEVEL SECURITY',tbl);
  EXECUTE format('CREATE POLICY tenant_guard ON %I TO lab32_app USING (tenant = nullif(current_setting(''lab32.tenant'',true),'''')) WITH CHECK (tenant = nullif(current_setting(''lab32.tenant'',true),''''))',tbl);
 END LOOP;
END $$;
INSERT INTO schema_migrations(version) VALUES(6);
COMMIT;
