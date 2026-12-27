-- Candidato: contrato de procedencia y aislamiento. Sólo clúster de fixture propio, rollback.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL search_path=lab32,pg_catalog;
DO $$
DECLARE n int;
BEGIN
 IF EXISTS(SELECT FROM pg_roles WHERE rolname=current_user AND (rolsuper OR rolbypassrls))
 OR pg_has_role(current_user,'lab32_owner','MEMBER')
 OR NOT pg_has_role(current_user,'lab32_app','MEMBER') THEN RAISE EXCEPTION 'unsafe role'; END IF;
 IF (SELECT array_agg(version ORDER BY version) FROM schema_migrations) NOT IN (ARRAY[1,2,3,4,5,6,7],ARRAY[1,2,3,4,5,6,7,8],ARRAY[1,2,3,4,5,6,7,8,9])
 THEN RAISE EXCEPTION 'v7 expected'; END IF;
 PERFORM set_config('lab32.tenant','lab-a',true);
 INSERT INTO assets VALUES('lab-a','origin-rls-fixture','fixture',1,1,1,0);
 INSERT INTO siem_stream(tenant,asset,generation,last_seq,last_digest,last_received,mode)
 VALUES('lab-a','origin-rls-fixture','fixture-gen',1,'fixture',1,'local_vm');
 INSERT INTO siem_events(tenant,event_no,asset,generation,batch_seq,offset_no,source,code,category,severity,count,observed,received,processed,tag,mode)
 VALUES('lab-a',900000001,'origin-rls-fixture','fixture-gen',1,1,'nginx','nginx_http_5xx','availability','warning',1,1,1,1,'fixture','local_vm');
 BEGIN
  INSERT INTO siem_events(tenant,event_no,asset,generation,batch_seq,offset_no,source,code,category,severity,count,observed,received,processed,tag,mode)
  VALUES('lab-a',900000002,'origin-rls-fixture','fixture-gen',1,2,'nginx','nginx_http_5xx','availability','warning',1,1,1,1,'fixture','unknown');
  RAISE EXCEPTION 'invalid mode accepted';
 EXCEPTION WHEN check_violation THEN NULL;
 END;
 PERFORM set_config('lab32.tenant','lab-b',true);
 IF EXISTS(SELECT FROM siem_events WHERE mode='local_vm' AND asset='origin-rls-fixture')
 OR EXISTS(SELECT FROM siem_stream WHERE asset='origin-rls-fixture') THEN RAISE EXCEPTION 'origin leak'; END IF;
 PERFORM set_config('lab32.tenant','lab-a',true);
 SELECT count(*) INTO n FROM siem_events WHERE mode='local_vm' AND asset='origin-rls-fixture';
 IF n<>1 THEN RAISE EXCEPTION 'own record absent'; END IF;
 BEGIN
  UPDATE siem_events SET mode='synthetic' WHERE asset='origin-rls-fixture';
  RAISE EXCEPTION 'mode update must be denied';
 EXCEPTION WHEN insufficient_privilege THEN NULL;
 END;
 RAISE NOTICE 'origin RLS contract passed (rollback follows)';
END $$;
ROLLBACK;
