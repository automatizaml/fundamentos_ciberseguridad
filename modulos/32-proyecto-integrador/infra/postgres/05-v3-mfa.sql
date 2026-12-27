-- Migración v2->v3, runtime detenido, sólo base nueva o fixture LAB32.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL ROLE lab32_owner;
SET LOCAL search_path=lab32,pg_catalog;
DO $$ BEGIN
 IF (SELECT array_agg(version ORDER BY version) FROM schema_migrations) IS DISTINCT FROM ARRAY[1,2]
 THEN RAISE EXCEPTION 'v2 expected'; END IF;
END $$;
CREATE TABLE mfa_active(tenant TEXT NOT NULL,uid TEXT NOT NULL,enrollment TEXT NOT NULL,
 kid TEXT NOT NULL,nonce BYTEA NOT NULL,ct BYTEA NOT NULL,last_step BIGINT NOT NULL CHECK(last_step>=0),
 PRIMARY KEY(tenant,uid),FOREIGN KEY(tenant,uid) REFERENCES users(tenant,id));
CREATE TABLE mfa_pending(tenant TEXT NOT NULL,uid TEXT NOT NULL,enrollment TEXT NOT NULL,
 kid TEXT NOT NULL,nonce BYTEA NOT NULL,ct BYTEA NOT NULL,session_hash TEXT NOT NULL,expires BIGINT NOT NULL,
 PRIMARY KEY(tenant,uid),FOREIGN KEY(tenant,uid) REFERENCES users(tenant,id));
CREATE TABLE mfa_recovery(tenant TEXT NOT NULL,uid TEXT NOT NULL,digest TEXT NOT NULL,
 PRIMARY KEY(tenant,uid,digest),FOREIGN KEY(tenant,uid) REFERENCES mfa_active(tenant,uid));
REVOKE ALL ON mfa_active,mfa_pending,mfa_recovery FROM PUBLIC;
GRANT SELECT,INSERT,UPDATE ON mfa_active TO lab32_app;
GRANT SELECT,INSERT,UPDATE,DELETE ON mfa_pending TO lab32_app;
GRANT SELECT,INSERT,DELETE ON mfa_recovery TO lab32_app;
DO $$
DECLARE tbl text;
BEGIN
 FOREACH tbl IN ARRAY ARRAY['mfa_active','mfa_pending','mfa_recovery'] LOOP
  EXECUTE format('ALTER TABLE %I ENABLE ROW LEVEL SECURITY',tbl);
  EXECUTE format('ALTER TABLE %I FORCE ROW LEVEL SECURITY',tbl);
  EXECUTE format('CREATE POLICY tenant_guard ON %I TO lab32_app USING (tenant = nullif(current_setting(''lab32.tenant'',true),'''')) WITH CHECK (tenant = nullif(current_setting(''lab32.tenant'',true),''''))',tbl);
 END LOOP;
END $$;
INSERT INTO schema_migrations(version) VALUES(3);
COMMIT;
