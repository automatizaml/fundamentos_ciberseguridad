-- Candidato no ejecutado. Usar solamente runtime local no privilegiado.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL search_path=lab32,pg_catalog;
DO $$
DECLARE n int;
BEGIN
 IF EXISTS(SELECT FROM pg_roles WHERE rolname=current_user AND (rolsuper OR rolbypassrls))
 OR pg_has_role(current_user,'lab32_owner','MEMBER')
 OR NOT pg_has_role(current_user,'lab32_app','MEMBER') THEN RAISE EXCEPTION 'unsafe role'; END IF;
 IF (SELECT array_agg(version ORDER BY version) FROM schema_migrations) NOT IN (ARRAY[1,2,3,4],ARRAY[1,2,3,4,5],ARRAY[1,2,3,4,5,6],ARRAY[1,2,3,4,5,6,7],ARRAY[1,2,3,4,5,6,7,8],ARRAY[1,2,3,4,5,6,7,8,9])
 THEN RAISE EXCEPTION 'v4 expected'; END IF;
 PERFORM set_config('lab32.tenant','lab-a',true);
 INSERT INTO assets VALUES('lab-a','fixture-agent','fixture',1,1,1,1);
 INSERT INTO agent_credentials(token_hash,tenant,asset,generation) VALUES('fixture-digest','lab-a','fixture-agent','fixture-gen');
 INSERT INTO agent_samples VALUES('lab-a','fixture-agent',1,'fixture-gen',1,1,'{}');
 PERFORM set_config('lab32.tenant','lab-b',true);
 IF EXISTS(SELECT FROM assets WHERE id='fixture-agent') OR EXISTS(SELECT FROM agent_samples WHERE asset='fixture-agent')
 THEN RAISE EXCEPTION 'read leak'; END IF;
 DELETE FROM agent_credentials WHERE token_hash='fixture-digest';
 GET DIAGNOSTICS n=ROW_COUNT;
 IF n<>0 THEN RAISE EXCEPTION 'cross delete'; END IF;
 UPDATE agent_credentials SET last_seq=2 WHERE token_hash='fixture-digest';
 GET DIAGNOSTICS n=ROW_COUNT;
 IF n<>0 THEN RAISE EXCEPTION 'cross update'; END IF;
 BEGIN
  INSERT INTO assets VALUES('lab-a','cross-write','fixture',1,1,1,0);
  RAISE EXCEPTION 'cross insert succeeded';
 EXCEPTION WHEN insufficient_privilege THEN NULL;
 END;
 PERFORM set_config('lab32.tenant','',true);
 IF EXISTS(SELECT FROM assets) OR EXISTS(SELECT FROM agent_samples) THEN RAISE EXCEPTION 'no context leak'; END IF;
 IF NOT EXISTS(SELECT FROM agent_credentials WHERE token_hash='fixture-digest') THEN RAISE EXCEPTION 'authentication lookup'; END IF;
 PERFORM set_config('lab32.tenant','lab-a',true);
 DELETE FROM agent_credentials WHERE token_hash='fixture-digest';
 GET DIAGNOSTICS n=ROW_COUNT;
 IF n<>1 THEN RAISE EXCEPTION 'own revocation failed'; END IF;
 RAISE NOTICE 'agent RLS contract passed (rollback follows)';
END $$;
ROLLBACK;
