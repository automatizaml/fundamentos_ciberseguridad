-- Ejecutar como login de app, sólo tras seed de aula. Todo el fixture se revierte.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL search_path=lab32,pg_catalog;
DO $$
DECLARE actor_a text; actor_b text; n integer;
BEGIN
  IF EXISTS(SELECT FROM pg_roles WHERE rolname=current_user AND (rolsuper OR rolbypassrls))
     OR current_user='lab32_owner' OR NOT pg_has_role(current_user,'lab32_app','MEMBER') THEN
     RAISE EXCEPTION 'role unsafe';
  END IF;
  SELECT id INTO STRICT actor_a FROM users WHERE login='lab-a-editor';
  SELECT id INTO STRICT actor_b FROM users WHERE login='lab-b-editor';
  PERFORM set_config('lab32.tenant','',true);
  IF (SELECT count(*) FROM docs)<>0 THEN RAISE EXCEPTION 'no context visible'; END IF;
  PERFORM set_config('lab32.tenant','lab-a',true);
  INSERT INTO docs(tenant,id,owner,purpose,version) VALUES('lab-a','contract-A',actor_a,'operations',1);
  BEGIN
    INSERT INTO docs(tenant,id,owner,purpose,version) VALUES('lab-b','contract-B',actor_b,'operations',1);
    RAISE EXCEPTION 'cross tenant write unexpectedly succeeded';
  EXCEPTION WHEN insufficient_privilege THEN NULL;
  END;
  PERFORM set_config('lab32.tenant','lab-b',true);
  IF EXISTS(SELECT 1 FROM docs WHERE id='contract-A') THEN RAISE EXCEPTION 'row leak'; END IF;
  INSERT INTO docs(tenant,id,owner,purpose,version) VALUES('lab-b','contract-B',actor_b,'operations',1);
  UPDATE docs SET version=2 WHERE id='contract-A';
  GET DIAGNOSTICS n=ROW_COUNT;
  IF n<>0 THEN RAISE EXCEPTION 'row mutation leak'; END IF;
  PERFORM set_config('lab32.tenant','lab-a',true);
  IF NOT EXISTS(SELECT 1 FROM docs WHERE id='contract-A' AND version=1)
     OR EXISTS(SELECT 1 FROM docs WHERE id='contract-B') THEN RAISE EXCEPTION 'RLS contract'; END IF;
  RAISE NOTICE 'fixture contract passed (rollback follows)';
END $$;
ROLLBACK;
