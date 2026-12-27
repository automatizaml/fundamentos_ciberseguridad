-- Candidato v7 -> v8 para API y reportes. Worker continuo sigue limitado a SQLite.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL ROLE lab32_owner;
SET LOCAL search_path=lab32,pg_catalog;
DO $$ BEGIN
 IF (SELECT array_agg(version ORDER BY version) FROM schema_migrations) IS DISTINCT FROM ARRAY[1,2,3,4,5,6,7]
 THEN RAISE EXCEPTION 'v7 expected'; END IF;
END $$;
CREATE TABLE siem_runtime(tenant TEXT PRIMARY KEY REFERENCES tenants(id),
 next_due BIGINT NOT NULL DEFAULT 0 CHECK(next_due>=0),last_attempt BIGINT,last_success BIGINT,last_failure BIGINT,
 failure_streak BIGINT NOT NULL DEFAULT 0 CHECK(failure_streak>=0),last_error TEXT CHECK(last_error IN ('integrity','processing')),
 cycles BIGINT NOT NULL DEFAULT 0 CHECK(cycles>=0),failures BIGINT NOT NULL DEFAULT 0 CHECK(failures>=0),
 last_duration_ms BIGINT NOT NULL DEFAULT 0 CHECK(last_duration_ms>=0));
CREATE TABLE siem_collector_report(tenant TEXT NOT NULL,asset TEXT NOT NULL,generation TEXT NOT NULL,sequence BIGINT NOT NULL,
 received BIGINT NOT NULL,observed BIGINT NOT NULL,payload TEXT NOT NULL,tag TEXT NOT NULL,PRIMARY KEY(tenant,asset),
 FOREIGN KEY(tenant,asset) REFERENCES assets(tenant,id));
REVOKE ALL ON siem_runtime,siem_collector_report FROM PUBLIC;
GRANT SELECT ON siem_runtime TO lab32_app;
GRANT SELECT,INSERT,UPDATE ON siem_collector_report TO lab32_app;
DO $$ 
DECLARE tbl text;
BEGIN
 FOREACH tbl IN ARRAY ARRAY['siem_runtime','siem_collector_report'] LOOP
  EXECUTE format('ALTER TABLE %I ENABLE ROW LEVEL SECURITY',tbl);
  EXECUTE format('ALTER TABLE %I FORCE ROW LEVEL SECURITY',tbl);
  EXECUTE format('CREATE POLICY tenant_guard ON %I TO lab32_app USING (tenant = nullif(current_setting(''lab32.tenant'',true),'''')) WITH CHECK (tenant = nullif(current_setting(''lab32.tenant'',true),''''))',tbl);
 END LOOP;
END $$;
INSERT INTO schema_migrations(version) VALUES(8);
COMMIT;
