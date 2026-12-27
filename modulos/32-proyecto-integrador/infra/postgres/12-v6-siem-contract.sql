-- Candidato de contrato RLS v6. Fixture propio, no producción; rollback.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL search_path=lab32,pg_catalog;
DO $$
DECLARE n int;
BEGIN
 IF EXISTS(SELECT FROM pg_roles WHERE rolname=current_user AND (rolsuper OR rolbypassrls))
 OR pg_has_role(current_user,'lab32_owner','MEMBER')
 OR NOT pg_has_role(current_user,'lab32_app','MEMBER') THEN RAISE EXCEPTION 'unsafe role'; END IF;
 IF (SELECT array_agg(version ORDER BY version) FROM schema_migrations) NOT IN (ARRAY[1,2,3,4,5,6],ARRAY[1,2,3,4,5,6,7],ARRAY[1,2,3,4,5,6,7,8],ARRAY[1,2,3,4,5,6,7,8,9])
 THEN RAISE EXCEPTION 'v6 expected'; END IF;
 PERFORM set_config('lab32.tenant','lab-a',true);
 INSERT INTO assets VALUES('lab-a','siem-rls-fixture','fixture',1,1,1,0);
 INSERT INTO siem_stream(tenant,asset,generation,last_seq,last_digest,last_received) VALUES('lab-a','siem-rls-fixture','fixture-gen',1,'fixture',1);
 INSERT INTO siem_queue VALUES('lab-a','siem-rls-fixture','fixture-gen',1,1,'{}','fixture','pending',NULL);
 INSERT INTO siem_events(tenant,event_no,asset,generation,batch_seq,offset_no,source,code,category,severity,count,observed,received,processed,tag)
 VALUES('lab-a',900000001,'siem-rls-fixture','fixture-gen',1,1,'linux','linux_auth_failure','authentication','warning',1,1,1,1,'fixture');
 INSERT INTO siem_stats(tenant) VALUES('lab-a') ON CONFLICT DO NOTHING;
 PERFORM set_config('lab32.tenant','lab-b',true);
 IF EXISTS(SELECT FROM siem_stream WHERE asset='siem-rls-fixture') OR EXISTS(SELECT FROM siem_queue WHERE asset='siem-rls-fixture')
 OR EXISTS(SELECT FROM siem_events WHERE asset='siem-rls-fixture') OR EXISTS(SELECT FROM siem_stats WHERE tenant='lab-a')
 THEN RAISE EXCEPTION 'siem leak'; END IF;
 DELETE FROM siem_events WHERE asset='siem-rls-fixture';
 GET DIAGNOSTICS n=ROW_COUNT;
 IF n<>0 THEN RAISE EXCEPTION 'cross event delete'; END IF;
 UPDATE siem_queue SET state='held' WHERE asset='siem-rls-fixture';
 GET DIAGNOSTICS n=ROW_COUNT;
 IF n<>0 THEN RAISE EXCEPTION 'cross queue update'; END IF;
 BEGIN
  INSERT INTO siem_queue VALUES('lab-a','siem-rls-fixture','fixture-gen',2,2,'{}','fixture','pending',NULL);
  RAISE EXCEPTION 'cross insert succeeded';
 EXCEPTION WHEN insufficient_privilege THEN NULL;
 END;
 PERFORM set_config('lab32.tenant','',true);
 IF EXISTS(SELECT FROM siem_stream) OR EXISTS(SELECT FROM siem_queue) OR EXISTS(SELECT FROM siem_events) OR EXISTS(SELECT FROM siem_stats)
 THEN RAISE EXCEPTION 'missing context leak'; END IF;
 PERFORM set_config('lab32.tenant','lab-a',true);
 IF NOT EXISTS(SELECT FROM siem_events WHERE asset='siem-rls-fixture') THEN RAISE EXCEPTION 'own read failed'; END IF;
 BEGIN
  UPDATE siem_events SET count=2 WHERE asset='siem-rls-fixture';
  RAISE EXCEPTION 'event update must be denied';
 EXCEPTION WHEN insufficient_privilege THEN NULL;
 END;
 DELETE FROM siem_queue WHERE asset='siem-rls-fixture';
 GET DIAGNOSTICS n=ROW_COUNT;
 IF n<>1 THEN RAISE EXCEPTION 'own queue delete failed'; END IF;
 RAISE NOTICE 'SIEM RLS contract passed (rollback follows)';
END $$;
ROLLBACK;
