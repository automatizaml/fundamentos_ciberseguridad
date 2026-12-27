-- Ejecutar como lab32_runtime, sólo base fixture, rollback.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL search_path=lab32,pg_catalog;
DO $$
DECLARE lo bigint := extract(epoch FROM date_trunc('day',clock_timestamp() AT TIME ZONE 'UTC') AT TIME ZONE 'UTC')::bigint;
 first_leaf oid;second_leaf oid;leaf text;n bigint;
BEGIN
 IF (SELECT array_agg(version ORDER BY version) FROM schema_migrations) IS DISTINCT FROM ARRAY[1,2,3,4,5,6,7,8,9]
 OR current_user<>'lab32_runtime' OR pg_has_role(current_user,'lab32_owner','MEMBER')
 OR EXISTS(SELECT FROM pg_roles WHERE rolname=current_user AND (rolsuper OR rolbypassrls)) THEN RAISE EXCEPTION 'unsafe role/schema'; END IF;
 PERFORM set_config('lab32.tenant','lab-a',true);
 INSERT INTO assets VALUES('lab-a','scale-rls-fixture','fixture',1,1,1,0);
 INSERT INTO siem_events VALUES('lab-a',900000011,'scale-rls-fixture','fixture-gen',1,1,'linux','linux_auth_failure','authentication','warning',1,lo,lo,lo,'fixture','synthetic');
 INSERT INTO siem_events VALUES('lab-a',900000012,'scale-rls-fixture','fixture-gen',1,2,'linux','linux_auth_failure','authentication','warning',1,lo+86400,lo+86400,lo+86400,'fixture','synthetic');
 SELECT tableoid INTO first_leaf FROM siem_events WHERE tenant='lab-a' AND event_no=900000011;
 SELECT tableoid INTO second_leaf FROM siem_events WHERE tenant='lab-a' AND event_no=900000012;
 IF first_leaf IS NULL OR second_leaf IS NULL OR first_leaf=second_leaf THEN RAISE EXCEPTION 'routing failed'; END IF;
 -- Same global event number in different partition, different natural key.
 BEGIN
  INSERT INTO siem_events VALUES('lab-a',900000011,'scale-rls-fixture','fixture-gen',1,3,'linux','linux_auth_failure','authentication','warning',1,lo+86400,lo+86400,lo+86400,'fixture','synthetic');
  RAISE EXCEPTION 'global event number duplicate accepted';
 EXCEPTION WHEN unique_violation THEN NULL;
 END;
 -- Same natural key, new event number and time.
 BEGIN
  INSERT INTO siem_events VALUES('lab-a',900000013,'scale-rls-fixture','fixture-gen',1,1,'linux','linux_auth_failure','authentication','warning',1,lo+86400,lo+86400,lo+86400,'fixture','synthetic');
  RAISE EXCEPTION 'global natural key duplicate accepted';
 EXCEPTION WHEN unique_violation THEN NULL;
 END;
 SELECT relname INTO leaf FROM pg_class WHERE oid=first_leaf;
 BEGIN
  EXECUTE format('SELECT count(*) FROM lab32.%I',leaf) INTO n;
  RAISE EXCEPTION 'direct child access granted';
 EXCEPTION WHEN insufficient_privilege THEN NULL;
 END;
 PERFORM set_config('lab32.tenant','lab-b',true);
 IF EXISTS(SELECT FROM siem_events WHERE asset='scale-rls-fixture') OR EXISTS(SELECT FROM siem_event_keys WHERE asset='scale-rls-fixture') THEN RAISE EXCEPTION 'cross tenant leak'; END IF;
 DELETE FROM siem_events WHERE asset='scale-rls-fixture';
 GET DIAGNOSTICS n=ROW_COUNT;
 IF n<>0 THEN RAISE EXCEPTION 'cross delete'; END IF;
 PERFORM set_config('lab32.tenant','',true);
 IF EXISTS(SELECT FROM siem_events) OR EXISTS(SELECT FROM siem_event_keys) THEN RAISE EXCEPTION 'missing GUC leak'; END IF;
 PERFORM set_config('lab32.tenant','lab-a',true);
 IF (SELECT count(*) FROM siem_event_keys WHERE asset='scale-rls-fixture')<>2 THEN RAISE EXCEPTION 'keys missing'; END IF;
 DELETE FROM siem_events WHERE asset='scale-rls-fixture';
 IF EXISTS(SELECT FROM siem_event_keys WHERE asset='scale-rls-fixture') THEN RAISE EXCEPTION 'key not pruned'; END IF;
 RAISE NOTICE 'partition, keys and RLS contract passed (rollback follows)';
END $$;
ROLLBACK;
