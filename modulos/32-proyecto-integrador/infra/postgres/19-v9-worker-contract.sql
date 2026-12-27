-- Ejecutar sólo como lab32_worker_runtime tras migración y seed ficticio.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL search_path=lab32,pg_catalog;
DO $$
BEGIN
 IF current_user<>'lab32_worker_runtime' OR session_user<>current_user
 OR NOT pg_has_role(current_user,'lab32_worker','USAGE')
 OR pg_has_role(current_user,'lab32_app','MEMBER')
 OR pg_has_role(current_user,'lab32_owner','MEMBER')
 OR pg_has_role(current_user,'lab32_seed','MEMBER')
 OR EXISTS(SELECT FROM pg_roles WHERE rolname=current_user AND (rolsuper OR rolbypassrls OR rolcreaterole OR rolcreatedb OR rolreplication))
 THEN RAISE EXCEPTION 'unsafe worker'; END IF;
 IF (SELECT array_agg(version ORDER BY version) FROM schema_migrations) IS DISTINCT FROM ARRAY[1,2,3,4,5,6,7,8,9] THEN RAISE EXCEPTION 'wrong schema'; END IF;
 IF has_any_column_privilege(current_user,'lab32.users','SELECT')
 OR has_any_column_privilege(current_user,'lab32.sessions','SELECT')
 OR has_any_column_privilege(current_user,'lab32.versions','SELECT')
 OR has_column_privilege(current_user,'lab32.agent_credentials','token_hash','SELECT')
 OR has_table_privilege(current_user,'lab32.siem_queue','INSERT')
 OR has_column_privilege(current_user,'lab32.soc_incidents','workflow','UPDATE')
 THEN RAISE EXCEPTION 'excess permissions'; END IF;
 PERFORM set_config('lab32.tenant','',true);
 IF EXISTS(SELECT FROM siem_runtime) OR EXISTS(SELECT FROM assets)
 OR EXISTS(SELECT FROM agent_credentials WHERE asset IS NOT NULL)
 OR EXISTS(SELECT FROM siem_events) OR EXISTS(SELECT FROM siem_event_keys)
 THEN RAISE EXCEPTION 'missing tenant leak'; END IF;
 PERFORM set_config('lab32.tenant','lab-a',true);
 INSERT INTO siem_runtime(tenant) VALUES('lab-a') ON CONFLICT DO NOTHING;
 IF NOT EXISTS(SELECT FROM siem_runtime WHERE tenant='lab-a') THEN RAISE EXCEPTION 'own runtime absent'; END IF;
 PERFORM set_config('lab32.tenant','lab-b',true);
 IF EXISTS(SELECT FROM siem_runtime WHERE tenant='lab-a') THEN RAISE EXCEPTION 'cross runtime leak'; END IF;
 BEGIN
  INSERT INTO siem_runtime(tenant) VALUES('lab-a') ON CONFLICT DO NOTHING;
  RAISE EXCEPTION 'cross runtime insert accepted';
 EXCEPTION WHEN insufficient_privilege THEN NULL;
 END;
 RAISE NOTICE 'worker role contract passed (rollback follows)';
END $$;
ROLLBACK;
