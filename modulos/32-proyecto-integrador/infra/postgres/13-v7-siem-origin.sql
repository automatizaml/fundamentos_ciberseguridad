-- Candidato v6 -> v7. Runtime detenido; backup y revisión previos.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL ROLE lab32_owner;
SET LOCAL search_path=lab32,pg_catalog;
DO $$ BEGIN
 IF (SELECT array_agg(version ORDER BY version) FROM schema_migrations) IS DISTINCT FROM ARRAY[1,2,3,4,5,6]
 THEN RAISE EXCEPTION 'v6 expected'; END IF;
END $$;
ALTER TABLE siem_stream ADD COLUMN mode TEXT NOT NULL DEFAULT 'synthetic' CHECK(mode IN ('synthetic','local_vm'));
ALTER TABLE siem_events ADD COLUMN mode TEXT NOT NULL DEFAULT 'synthetic' CHECK(mode IN ('synthetic','local_vm'));
CREATE INDEX idx_siem_mode ON siem_events(tenant,mode,event_no);
INSERT INTO schema_migrations(version) VALUES(7);
COMMIT;
