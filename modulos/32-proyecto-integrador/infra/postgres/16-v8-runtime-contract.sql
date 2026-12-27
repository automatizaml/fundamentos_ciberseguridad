-- Candidato API y RLS. Sólo fixture autorizado, rollback. No valida worker PG.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL search_path=lab32,pg_catalog;
DO $$
DECLARE n int;
BEGIN
 IF EXISTS(SELECT FROM pg_roles WHERE rolname=current_user AND (rolsuper OR rolbypassrls))
 OR pg_has_role(current_user,'lab32_owner','MEMBER')
 OR NOT pg_has_role(current_user,'lab32_app','MEMBER') THEN RAISE EXCEPTION 'unsafe role'; END IF;
 IF (SELECT array_agg(version ORDER BY version) FROM schema_migrations) NOT IN (ARRAY[1,2,3,4,5,6,7,8],ARRAY[1,2,3,4,5,6,7,8,9])
 THEN RAISE EXCEPTION 'v8 expected'; END IF;
 PERFORM set_config('lab32.tenant','lab-a',true);
 INSERT INTO assets VALUES('lab-a','runtime-rls-fixture','fixture',1,1,1,0);
 INSERT INTO siem_collector_report(tenant,asset,generation,sequence,received,observed,payload,tag)
 VALUES('lab-a','runtime-rls-fixture','fixture-gen',1,1,1,'[]','fixture');
 BEGIN
  INSERT INTO siem_runtime(tenant) VALUES('lab-a');
  RAISE EXCEPTION 'runtime must be read-only in PG';
 EXCEPTION WHEN insufficient_privilege THEN NULL;
 END;
 PERFORM set_config('lab32.tenant','lab-b',true);
 IF EXISTS(SELECT FROM siem_collector_report WHERE asset='runtime-rls-fixture')
 OR EXISTS(SELECT FROM siem_runtime WHERE tenant='lab-a') THEN RAISE EXCEPTION 'runtime leak'; END IF;
 UPDATE siem_collector_report SET payload='[]' WHERE asset='runtime-rls-fixture';
 GET DIAGNOSTICS n=ROW_COUNT;
 IF n<>0 THEN RAISE EXCEPTION 'cross report update'; END IF;
 BEGIN
  INSERT INTO siem_collector_report(tenant,asset,generation,sequence,received,observed,payload,tag)
  VALUES('lab-a','runtime-rls-fixture','fixture-gen',2,2,2,'[]','fixture');
  RAISE EXCEPTION 'cross insert succeeded';
 EXCEPTION WHEN insufficient_privilege THEN NULL;
 END;
 PERFORM set_config('lab32.tenant','',true);
 IF EXISTS(SELECT FROM siem_collector_report) OR EXISTS(SELECT FROM siem_runtime) THEN RAISE EXCEPTION 'missing context leak'; END IF;
 PERFORM set_config('lab32.tenant','lab-a',true);
 IF NOT EXISTS(SELECT FROM siem_collector_report WHERE asset='runtime-rls-fixture') THEN RAISE EXCEPTION 'own report absent'; END IF;
 RAISE NOTICE 'report/API RLS contract passed (rollback follows)';
END $$;
ROLLBACK;
