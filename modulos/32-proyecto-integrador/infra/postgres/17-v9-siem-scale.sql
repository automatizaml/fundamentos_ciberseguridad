-- CANDIDATO PostgreSQL 17, no ejecutar en producción. Detener API y workers,
-- probar backup/restore independiente. Administrador de clúster de aula.
\set ON_ERROR_STOP on
BEGIN;
CREATE ROLE lab32_worker NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS NOREPLICATION;
SET LOCAL ROLE lab32_owner;
SET LOCAL search_path=lab32,pg_catalog;
DO $$ BEGIN
 IF (SELECT array_agg(version ORDER BY version) FROM schema_migrations) IS DISTINCT FROM ARRAY[1,2,3,4,5,6,7,8]
 THEN RAISE EXCEPTION 'v8 expected'; END IF;
 IF (SELECT status FROM system_state WHERE id=1) IS DISTINCT FROM 'LAB_READY'
 THEN RAISE EXCEPTION 'gate closed'; END IF;
END $$;
-- Migración offline: el propietario sólo lee el original para copiar y comparar.
-- NO FORCE es transaccional; nadie debe estar conectado operativamente.
LOCK TABLE siem_events IN ACCESS EXCLUSIVE MODE;
ALTER TABLE siem_events NO FORCE ROW LEVEL SECURITY;
ALTER TABLE siem_events RENAME TO siem_events_v8;
-- Registro estrecho, no particionado: unicidades globales entre días.
CREATE TABLE siem_event_keys(
 tenant TEXT NOT NULL,event_no BIGINT NOT NULL,asset TEXT NOT NULL,generation TEXT NOT NULL,
 batch_seq BIGINT NOT NULL,offset_no BIGINT NOT NULL,received BIGINT NOT NULL,
 PRIMARY KEY(tenant,event_no),
 UNIQUE(tenant,asset,generation,batch_seq,offset_no),
 UNIQUE(tenant,event_no,asset,generation,batch_seq,offset_no,received),
 FOREIGN KEY(tenant,asset) REFERENCES assets(tenant,id));
CREATE TABLE siem_events(
 tenant TEXT NOT NULL,event_no BIGINT NOT NULL,asset TEXT NOT NULL,generation TEXT NOT NULL,
 batch_seq BIGINT NOT NULL,offset_no BIGINT NOT NULL,source TEXT NOT NULL,code TEXT NOT NULL,
 category TEXT NOT NULL,severity TEXT NOT NULL,count BIGINT NOT NULL CHECK(count BETWEEN 1 AND 100),
 observed BIGINT NOT NULL,received BIGINT NOT NULL,processed BIGINT NOT NULL,tag TEXT NOT NULL,
 mode TEXT NOT NULL DEFAULT 'synthetic' CHECK(mode IN ('synthetic','local_vm')),
 CONSTRAINT siem_events_v9_pk PRIMARY KEY(tenant,event_no,received),
 CONSTRAINT siem_events_v9_key FOREIGN KEY(tenant,event_no,asset,generation,batch_seq,offset_no,received)
 REFERENCES siem_event_keys(tenant,event_no,asset,generation,batch_seq,offset_no,received))
 PARTITION BY RANGE(received);
-- Crear días UTC desde dos días atrás a catorce días después. Default conserva
-- registros históricos/futuros inesperados sin perderlos. No se elimina automáticamente.
DO $$
DECLARE base date := (clock_timestamp() AT TIME ZONE 'UTC')::date;
 d date; name text; lo bigint; hi bigint;
BEGIN
 FOR i IN -2..14 LOOP
  d:=base+i; name:='siem_events_d_'||to_char(d,'YYYYMMDD');
  lo:=extract(epoch FROM (d::timestamp AT TIME ZONE 'UTC'))::bigint;
  hi:=lo+86400;
  EXECUTE format('CREATE TABLE %I PARTITION OF siem_events FOR VALUES FROM (%s) TO (%s)',name,lo,hi);
  EXECUTE format('REVOKE ALL ON %I FROM PUBLIC',name);
  EXECUTE format('ALTER TABLE %I ENABLE ROW LEVEL SECURITY',name);
  EXECUTE format('ALTER TABLE %I FORCE ROW LEVEL SECURITY',name);
 END LOOP;
END $$;
CREATE TABLE siem_events_default PARTITION OF siem_events DEFAULT;
REVOKE ALL ON siem_events_default FROM PUBLIC;
ALTER TABLE siem_events_default ENABLE ROW LEVEL SECURITY;
ALTER TABLE siem_events_default FORCE ROW LEVEL SECURITY;
CREATE INDEX idx_siem_v9_window ON siem_events(tenant,asset,generation,received);
CREATE INDEX idx_siem_v9_search ON siem_events(tenant,source,code,event_no);
CREATE INDEX idx_siem_v9_mode ON siem_events(tenant,mode,event_no);
CREATE INDEX idx_siem_v9_retention ON siem_events(tenant,received);
-- Trigger invoker: sin elevación; misma transacción, mismo contexto RLS.
CREATE FUNCTION siem_key_insert() RETURNS trigger LANGUAGE plpgsql
 SET search_path=pg_catalog,lab32 AS $$
BEGIN
 INSERT INTO lab32.siem_event_keys(tenant,event_no,asset,generation,batch_seq,offset_no,received)
 VALUES(NEW.tenant,NEW.event_no,NEW.asset,NEW.generation,NEW.batch_seq,NEW.offset_no,NEW.received);
 RETURN NEW;
END $$;
CREATE FUNCTION siem_key_delete() RETURNS trigger LANGUAGE plpgsql
 SET search_path=pg_catalog,lab32 AS $$
BEGIN
 DELETE FROM lab32.siem_event_keys WHERE tenant=OLD.tenant AND event_no=OLD.event_no;
 IF NOT FOUND THEN RAISE EXCEPTION 'missing global event key'; END IF;
 RETURN OLD;
END $$;
REVOKE ALL ON FUNCTION siem_key_insert(),siem_key_delete() FROM PUBLIC;
CREATE TRIGGER siem_key_on_insert BEFORE INSERT ON siem_events FOR EACH ROW EXECUTE FUNCTION siem_key_insert();
CREATE TRIGGER siem_key_on_delete AFTER DELETE ON siem_events FOR EACH ROW EXECUTE FUNCTION siem_key_delete();
INSERT INTO siem_events(tenant,event_no,asset,generation,batch_seq,offset_no,source,code,category,severity,count,observed,received,processed,tag,mode)
 SELECT tenant,event_no,asset,generation,batch_seq,offset_no,source,code,category,severity,count,observed,received,processed,tag,mode FROM siem_events_v8;
DO $$ BEGIN
 IF (SELECT count(*) FROM siem_events_v8) <> (SELECT count(*) FROM siem_events)
 OR (SELECT count(*) FROM siem_event_keys) <> (SELECT count(*) FROM siem_events)
 OR EXISTS(SELECT * FROM siem_events_v8 EXCEPT ALL SELECT * FROM siem_events)
 OR EXISTS(SELECT * FROM siem_events EXCEPT ALL SELECT * FROM siem_events_v8)
 THEN RAISE EXCEPTION 'migration mismatch'; END IF;
END $$;
DROP TABLE siem_events_v8;
-- Parent access only; direct leaf SELECT/INSERT denied. Registry obeys same RLS.
REVOKE ALL ON siem_events,siem_event_keys FROM PUBLIC;
GRANT SELECT,INSERT,DELETE ON siem_events,siem_event_keys TO lab32_app,lab32_worker;
DO $$
DECLARE tbl text;
BEGIN
 FOREACH tbl IN ARRAY ARRAY['siem_events','siem_event_keys'] LOOP
  EXECUTE format('ALTER TABLE %I ENABLE ROW LEVEL SECURITY',tbl);
  EXECUTE format('ALTER TABLE %I FORCE ROW LEVEL SECURITY',tbl);
  EXECUTE format('CREATE POLICY tenant_guard ON %I TO lab32_app,lab32_worker USING (tenant=nullif(current_setting(''lab32.tenant'',true),'''')) WITH CHECK (tenant=nullif(current_setting(''lab32.tenant'',true),''''))',tbl);
 END LOOP;
END $$;
GRANT USAGE ON SCHEMA lab32 TO lab32_worker;
GRANT SELECT ON schema_migrations,system_state,tenants,assets,agent_samples,soc_policy,siem_stream TO lab32_worker;
GRANT SELECT(tenant,asset,generation,last_seq,last_received) ON agent_credentials TO lab32_worker;
GRANT SELECT,UPDATE(state,reason),DELETE ON siem_queue TO lab32_worker;
GRANT SELECT,INSERT,UPDATE ON siem_stats,siem_runtime,siem_collector_report,soc_overflow TO lab32_worker;
GRANT SELECT,INSERT ON soc_incidents TO lab32_worker;
GRANT UPDATE(signal,severity,peak,last_seen,last_sample,occurrences,last_evidence,last_tag,revision,updated_at,event_index) ON soc_incidents TO lab32_worker;
GRANT SELECT,INSERT,DELETE ON soc_events TO lab32_worker;
GRANT SELECT(tenant,seq,hash),INSERT ON audit TO lab32_worker;
DO $$
DECLARE tbl text;
BEGIN
 FOREACH tbl IN ARRAY ARRAY['assets','agent_samples','agent_credentials','soc_policy','siem_stream','siem_queue','siem_stats','siem_runtime','siem_collector_report','soc_overflow','soc_incidents','soc_events','audit'] LOOP
  EXECUTE format('CREATE POLICY worker_guard ON %I TO lab32_worker USING (tenant=nullif(current_setting(''lab32.tenant'',true),'''')) WITH CHECK (tenant=nullif(current_setting(''lab32.tenant'',true),''''))',tbl);
 END LOOP;
END $$;
INSERT INTO schema_migrations(version) VALUES(9);
COMMIT;
