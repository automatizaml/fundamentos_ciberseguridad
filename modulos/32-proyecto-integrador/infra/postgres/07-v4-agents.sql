-- Migración propuesta v3 -> v4. Runtime detenido; validar en staging.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL ROLE lab32_owner;
SET LOCAL search_path=lab32,pg_catalog;
DO $$ BEGIN
 IF (SELECT array_agg(version ORDER BY version) FROM schema_migrations) IS DISTINCT FROM ARRAY[1,2,3]
 THEN RAISE EXCEPTION 'v3 expected'; END IF;
END $$;
CREATE TABLE assets(tenant TEXT NOT NULL,id TEXT NOT NULL,label TEXT NOT NULL,
 enabled INTEGER NOT NULL CHECK(enabled IN (0,1)),revision INTEGER NOT NULL CHECK(revision>=1),
 created BIGINT NOT NULL,sample_index BIGINT NOT NULL DEFAULT 0 CHECK(sample_index>=0),
 PRIMARY KEY(tenant,id),FOREIGN KEY(tenant) REFERENCES tenants(id));
CREATE TABLE agent_credentials(token_hash TEXT PRIMARY KEY,tenant TEXT NOT NULL,asset TEXT NOT NULL,
 generation TEXT NOT NULL,last_seq BIGINT NOT NULL DEFAULT 0,last_digest TEXT NOT NULL DEFAULT '',
 last_received BIGINT NOT NULL DEFAULT 0,UNIQUE(tenant,asset),
 FOREIGN KEY(tenant,asset) REFERENCES assets(tenant,id));
CREATE TABLE agent_samples(tenant TEXT NOT NULL,asset TEXT NOT NULL,sample_no BIGINT NOT NULL,
 generation TEXT NOT NULL,sequence BIGINT NOT NULL,received BIGINT NOT NULL,payload TEXT NOT NULL,
 PRIMARY KEY(tenant,asset,sample_no),FOREIGN KEY(tenant,asset) REFERENCES assets(tenant,id));
REVOKE ALL ON assets,agent_credentials,agent_samples FROM PUBLIC;
GRANT SELECT,INSERT,UPDATE ON assets TO lab32_app;
GRANT SELECT,INSERT,UPDATE,DELETE ON agent_credentials TO lab32_app;
GRANT SELECT,INSERT,DELETE ON agent_samples TO lab32_app;
DO $$
DECLARE tbl text;
BEGIN
 FOREACH tbl IN ARRAY ARRAY['assets','agent_samples','agent_credentials'] LOOP
  EXECUTE format('ALTER TABLE %I ENABLE ROW LEVEL SECURITY',tbl);
  EXECUTE format('ALTER TABLE %I FORCE ROW LEVEL SECURITY',tbl);
  EXECUTE format('CREATE POLICY tenant_guard ON %I TO lab32_app USING (tenant = nullif(current_setting(''lab32.tenant'',true),'''')) WITH CHECK (tenant = nullif(current_setting(''lab32.tenant'',true),''''))',tbl);
 END LOOP;
END $$;
-- Excepción necesaria para autenticar antes de establecer el tenant.
-- Sólo digest y metadatos; las escrituras mantienen la política tenant_guard.
CREATE POLICY auth_agent_read ON agent_credentials FOR SELECT TO lab32_app USING (true);
INSERT INTO schema_migrations(version) VALUES(4);
COMMIT;
