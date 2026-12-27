-- Candidato offline: ampliar próximos 14 días UTC, sin borrar ni mover filas.
-- Si default contiene datos del día, fail closed; preservar y planificar evacuación.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL ROLE lab32_owner;
SET LOCAL search_path=lab32,pg_catalog;
DO $$ BEGIN
 IF (SELECT array_agg(version ORDER BY version) FROM schema_migrations) IS DISTINCT FROM ARRAY[1,2,3,4,5,6,7,8,9]
 OR (SELECT status FROM system_state WHERE id=1) IS DISTINCT FROM 'LAB_READY' THEN RAISE EXCEPTION 'gate'; END IF;
END $$;
LOCK TABLE siem_events IN ACCESS EXCLUSIVE MODE;
ALTER TABLE siem_events_default NO FORCE ROW LEVEL SECURITY;
DO $$
DECLARE base date := (clock_timestamp() AT TIME ZONE 'UTC')::date; d date; name text; lo bigint; hi bigint;
BEGIN
 FOR i IN 0..14 LOOP
  d:=base+i;name:='siem_events_d_'||to_char(d,'YYYYMMDD');
  lo:=extract(epoch FROM (d::timestamp AT TIME ZONE 'UTC'))::bigint;hi:=lo+86400;
  IF to_regclass('lab32.'||name) IS NOT NULL THEN
   IF NOT EXISTS(SELECT FROM pg_inherits WHERE inhparent='lab32.siem_events'::regclass AND inhrelid=to_regclass('lab32.'||name))
   THEN RAISE EXCEPTION 'partition name collision'; END IF;
   CONTINUE;
  END IF;
  IF EXISTS(SELECT FROM siem_events_default WHERE received>=lo AND received<hi) THEN RAISE EXCEPTION 'default overlaps; review offline'; END IF;
  EXECUTE format('CREATE TABLE %I PARTITION OF siem_events FOR VALUES FROM (%s) TO (%s)',name,lo,hi);
  EXECUTE format('REVOKE ALL ON %I FROM PUBLIC',name);
  EXECUTE format('ALTER TABLE %I ENABLE ROW LEVEL SECURITY',name);
  EXECUTE format('ALTER TABLE %I FORCE ROW LEVEL SECURITY',name);
 END LOOP;
END $$;
ALTER TABLE siem_events_default FORCE ROW LEVEL SECURITY;
COMMIT;
