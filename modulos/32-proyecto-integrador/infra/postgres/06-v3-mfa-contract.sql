-- Candidato: SQL RLS MFA en fixture PostgreSQL local. No usar secretos reales.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL search_path=lab32,pg_catalog;
DO $$
DECLARE a text; b text; n integer;
BEGIN
 IF EXISTS(SELECT FROM pg_roles WHERE rolname=current_user AND (rolsuper OR rolbypassrls))
     OR pg_has_role(current_user,'lab32_owner','MEMBER')
     OR NOT pg_has_role(current_user,'lab32_app','MEMBER') THEN RAISE EXCEPTION 'unsafe role'; END IF;
 IF (SELECT array_agg(version ORDER BY version) FROM schema_migrations) NOT IN (ARRAY[1,2,3],ARRAY[1,2,3,4],ARRAY[1,2,3,4,5],ARRAY[1,2,3,4,5,6],ARRAY[1,2,3,4,5,6,7],ARRAY[1,2,3,4,5,6,7,8],ARRAY[1,2,3,4,5,6,7,8,9])
 THEN RAISE EXCEPTION 'schema version'; END IF;
 SELECT id INTO STRICT a FROM users WHERE login='lab-a-editor';
 SELECT id INTO STRICT b FROM users WHERE login='lab-b-editor';
 PERFORM set_config('lab32.tenant','lab-a',true);
 INSERT INTO mfa_active VALUES('lab-a',a,'fixture','fixture','\x00','\x00',1);
 INSERT INTO mfa_recovery VALUES('lab-a',a,'fixture-digest');
 INSERT INTO mfa_pending VALUES('lab-a',a,'fixture','fixture','\x00','\x00','fixture',100);
 BEGIN
  INSERT INTO mfa_active VALUES('lab-b',b,'fixture','fixture','\x00','\x00',1);
  RAISE EXCEPTION 'cross tenant insert succeeded';
 EXCEPTION WHEN insufficient_privilege THEN NULL;
 END;
 PERFORM set_config('lab32.tenant','lab-b',true);
 IF EXISTS(SELECT FROM mfa_active) OR EXISTS(SELECT FROM mfa_pending) OR EXISTS(SELECT FROM mfa_recovery)
 THEN RAISE EXCEPTION 'read leak'; END IF;
 DELETE FROM mfa_recovery WHERE uid=a;
 GET DIAGNOSTICS n=ROW_COUNT;
 IF n<>0 THEN RAISE EXCEPTION 'cross delete'; END IF;
 PERFORM set_config('lab32.tenant','',true);
 IF EXISTS(SELECT FROM mfa_active) THEN RAISE EXCEPTION 'missing context'; END IF;
 PERFORM set_config('lab32.tenant','lab-a',true);
 UPDATE mfa_active SET last_step=2 WHERE uid=a AND last_step<2;
 GET DIAGNOSTICS n=ROW_COUNT;
 IF n<>1 THEN RAISE EXCEPTION 'own update'; END IF;
 DELETE FROM mfa_recovery WHERE uid=a;
 GET DIAGNOSTICS n=ROW_COUNT;
 IF n<>1 THEN RAISE EXCEPTION 'own consumption'; END IF;
 RAISE NOTICE 'MFA RLS contract passed (rollback follows)';
END $$;
ROLLBACK;
