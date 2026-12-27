-- Contrato candidato RLS v5. Sólo roles del sandbox y fixture aislado, rollback.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL search_path=lab32,pg_catalog;
DO $$
DECLARE n int;
BEGIN
 IF EXISTS(SELECT FROM pg_roles WHERE rolname=current_user AND (rolsuper OR rolbypassrls))
 OR pg_has_role(current_user,'lab32_owner','MEMBER')
 OR NOT pg_has_role(current_user,'lab32_app','MEMBER') THEN RAISE EXCEPTION 'unsafe role'; END IF;
 IF (SELECT array_agg(version ORDER BY version) FROM schema_migrations) NOT IN (ARRAY[1,2,3,4,5],ARRAY[1,2,3,4,5,6],ARRAY[1,2,3,4,5,6,7],ARRAY[1,2,3,4,5,6,7,8],ARRAY[1,2,3,4,5,6,7,8,9])
 THEN RAISE EXCEPTION 'v5 expected'; END IF;
 PERFORM set_config('lab32.tenant','lab-a',true);
 INSERT INTO assets VALUES('lab-a','soc-rls-fixture','fixture',1,1,1,0);
 INSERT INTO soc_policy VALUES('lab-a',1,'{}') ON CONFLICT (tenant) DO NOTHING;
 INSERT INTO soc_incidents(tenant,id,asset,rule,workflow,signal,severity,peak,owner,revision,opened_at,updated_at,last_seen,last_sample,occurrences,event_index,first_evidence,last_evidence,first_tag,last_tag)
 VALUES('lab-a','soc-rls-case','soc-rls-fixture','disk_capacity','open','present','warning','warning',NULL,1,1,1,1,1,1,1,'{}','{}','fixture','fixture');
 INSERT INTO soc_events VALUES('lab-a','soc-rls-case',1,1,'system:soc','opened','{}','fixture');
 INSERT INTO soc_overflow VALUES('lab-a',1,1) ON CONFLICT(tenant) DO NOTHING;
 PERFORM set_config('lab32.tenant','lab-b',true);
 IF EXISTS(SELECT FROM soc_incidents WHERE id='soc-rls-case') OR EXISTS(SELECT FROM soc_events WHERE incident='soc-rls-case')
 OR EXISTS(SELECT FROM soc_policy WHERE tenant='lab-a') OR EXISTS(SELECT FROM soc_overflow WHERE tenant='lab-a')
 THEN RAISE EXCEPTION 'soc read leak'; END IF;
 UPDATE soc_incidents SET signal='clear' WHERE id='soc-rls-case';
 GET DIAGNOSTICS n=ROW_COUNT;
 IF n<>0 THEN RAISE EXCEPTION 'cross case update'; END IF;
 DELETE FROM soc_events WHERE incident='soc-rls-case';
 GET DIAGNOSTICS n=ROW_COUNT;
 IF n<>0 THEN RAISE EXCEPTION 'cross event delete'; END IF;
 BEGIN
  INSERT INTO soc_events VALUES('lab-a','soc-rls-case',2,1,'fixture','opened','{}','fixture');
  RAISE EXCEPTION 'cross insert succeeded';
 EXCEPTION WHEN insufficient_privilege THEN NULL;
 END;
 PERFORM set_config('lab32.tenant','',true);
 IF EXISTS(SELECT FROM soc_incidents) OR EXISTS(SELECT FROM soc_events) OR EXISTS(SELECT FROM soc_policy) OR EXISTS(SELECT FROM soc_overflow)
 THEN RAISE EXCEPTION 'missing context leak'; END IF;
 PERFORM set_config('lab32.tenant','lab-a',true);
 IF NOT EXISTS(SELECT FROM soc_incidents WHERE id='soc-rls-case') THEN RAISE EXCEPTION 'own case read failed'; END IF;
 UPDATE soc_incidents SET signal='clear' WHERE id='soc-rls-case';
 GET DIAGNOSTICS n=ROW_COUNT;
 IF n<>1 THEN RAISE EXCEPTION 'own case update failed'; END IF;
 RAISE NOTICE 'SOC RLS contract passed (rollback follows)';
END $$;
ROLLBACK;
