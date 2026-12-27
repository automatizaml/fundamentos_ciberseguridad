-- Candidato v4 -> v5, runtime detenido y backup verificado.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL ROLE lab32_owner;
SET LOCAL search_path=lab32,pg_catalog;
DO $$ BEGIN
 IF (SELECT array_agg(version ORDER BY version) FROM schema_migrations) IS DISTINCT FROM ARRAY[1,2,3,4]
 THEN RAISE EXCEPTION 'v4 expected'; END IF;
END $$;
CREATE TABLE soc_policy(tenant TEXT PRIMARY KEY REFERENCES tenants(id),revision BIGINT NOT NULL CHECK(revision>=1),config TEXT NOT NULL);
CREATE TABLE soc_incidents(tenant TEXT NOT NULL,id TEXT NOT NULL,asset TEXT NOT NULL,rule TEXT NOT NULL,
 workflow TEXT NOT NULL CHECK(workflow IN ('open','acknowledged','investigating','resolved')),
 signal TEXT NOT NULL CHECK(signal IN ('present','clear','unknown','inactive')),
 severity TEXT NOT NULL CHECK(severity IN ('info','warning','critical')),peak TEXT NOT NULL CHECK(peak IN ('info','warning','critical')),
 owner TEXT,revision BIGINT NOT NULL CHECK(revision>=1),opened_at BIGINT NOT NULL,updated_at BIGINT NOT NULL,
 last_seen BIGINT NOT NULL,last_sample BIGINT NOT NULL CHECK(last_sample>=0),occurrences BIGINT NOT NULL CHECK(occurrences>=1),
 event_index BIGINT NOT NULL CHECK(event_index>=0),first_evidence TEXT NOT NULL,last_evidence TEXT NOT NULL,
 first_tag TEXT NOT NULL,last_tag TEXT NOT NULL,
 resolved_at BIGINT,resolution TEXT CHECK(resolution IN ('recovered','retired')),
 PRIMARY KEY(tenant,id),FOREIGN KEY(tenant,asset) REFERENCES assets(tenant,id),FOREIGN KEY(tenant,owner) REFERENCES users(tenant,id),
 CHECK((workflow='resolved' AND resolved_at IS NOT NULL AND resolution IS NOT NULL)
 OR (workflow<>'resolved' AND resolved_at IS NULL AND resolution IS NULL)));
CREATE UNIQUE INDEX idx_soc_active ON soc_incidents(tenant,asset,rule) WHERE workflow<>'resolved';
CREATE INDEX idx_soc_owner ON soc_incidents(tenant,owner,workflow);
CREATE TABLE soc_events(tenant TEXT NOT NULL,incident TEXT NOT NULL,event_no BIGINT NOT NULL,stamp BIGINT NOT NULL,
 actor TEXT NOT NULL,kind TEXT NOT NULL,details TEXT NOT NULL,tag TEXT NOT NULL,PRIMARY KEY(tenant,incident,event_no),
 FOREIGN KEY(tenant,incident) REFERENCES soc_incidents(tenant,id));
CREATE TABLE soc_overflow(tenant TEXT PRIMARY KEY REFERENCES tenants(id),n BIGINT NOT NULL CHECK(n>=0),last_seen BIGINT NOT NULL);
REVOKE ALL ON soc_policy,soc_incidents,soc_events,soc_overflow FROM PUBLIC;
GRANT SELECT,INSERT,UPDATE ON soc_policy,soc_incidents,soc_overflow TO lab32_app;
GRANT SELECT,INSERT,DELETE ON soc_events TO lab32_app;
DO $$
DECLARE tbl text;
BEGIN
 FOREACH tbl IN ARRAY ARRAY['soc_policy','soc_incidents','soc_events','soc_overflow'] LOOP
  EXECUTE format('ALTER TABLE %I ENABLE ROW LEVEL SECURITY',tbl);
  EXECUTE format('ALTER TABLE %I FORCE ROW LEVEL SECURITY',tbl);
  EXECUTE format('CREATE POLICY tenant_guard ON %I TO lab32_app USING (tenant = nullif(current_setting(''lab32.tenant'',true),'''')) WITH CHECK (tenant = nullif(current_setting(''lab32.tenant'',true),''''))',tbl);
 END LOOP;
END $$;
INSERT INTO schema_migrations(version) VALUES(5);
COMMIT;
