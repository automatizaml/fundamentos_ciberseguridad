-- Prueba SQL candidata: ejecutar sólo como lab32_runtime en fixture nuevo, rollback.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL search_path=lab32,pg_catalog;
DO $$
DECLARE a text; b text; m text; n integer;
BEGIN
  IF EXISTS(SELECT FROM pg_roles WHERE rolname=current_user AND (rolsuper OR rolbypassrls))
      OR pg_has_role(current_user,'lab32_owner','MEMBER')
      OR NOT pg_has_role(current_user,'lab32_app','MEMBER') THEN RAISE EXCEPTION 'role unsafe'; END IF;
  IF coalesce((SELECT array_agg(version ORDER BY version) FROM schema_migrations),ARRAY[]::integer[]) NOT IN (ARRAY[1,2],ARRAY[1,2,3],ARRAY[1,2,3,4],ARRAY[1,2,3,4,5],ARRAY[1,2,3,4,5,6],ARRAY[1,2,3,4,5,6,7],ARRAY[1,2,3,4,5,6,7,8],ARRAY[1,2,3,4,5,6,7,8,9]) THEN RAISE EXCEPTION 'schema'; END IF;
  SELECT id INTO STRICT a FROM users WHERE login='lab-a-editor';
  SELECT id INTO STRICT b FROM users WHERE login='lab-b-editor';
  SELECT id INTO STRICT m FROM users WHERE login='lab-a-manager';
  PERFORM set_config('lab32.tenant','',true);
  UPDATE users SET enabled=0 WHERE id=a;
  GET DIAGNOSTICS n=ROW_COUNT;
  IF n<>0 THEN RAISE EXCEPTION 'missing context'; END IF;
  PERFORM set_config('lab32.tenant','lab-a',true);
  UPDATE users SET role='reader',revision=revision+1 WHERE id=a;
  GET DIAGNOSTICS n=ROW_COUNT;
  IF n<>1 THEN RAISE EXCEPTION 'own allowed'; END IF;
  UPDATE users SET enabled=0 WHERE id=b OR id=m;
  GET DIAGNOSTICS n=ROW_COUNT;
  IF n<>0 THEN RAISE EXCEPTION 'tenant or manager mutation'; END IF;
  BEGIN
    UPDATE users SET role='manager' WHERE id=a;
    RAISE EXCEPTION 'elevation succeeded';
  EXCEPTION WHEN insufficient_privilege THEN NULL;
  END;
  BEGIN
    UPDATE users SET password='fixture' WHERE id=a;
    RAISE EXCEPTION 'protected column succeeded';
  EXCEPTION WHEN insufficient_privilege THEN NULL;
  END;
  BEGIN
    INSERT INTO users(id,tenant,login,password,role,enabled) VALUES('contract-b','lab-b','lab-b-user-contract','not-a-login','reader',1);
    RAISE EXCEPTION 'cross tenant insert succeeded';
  EXCEPTION WHEN insufficient_privilege THEN NULL;
  END;
  INSERT INTO users(id,tenant,login,password,role,enabled) VALUES('contract-a','lab-a','lab-a-user-contract','not-a-login','reader',1);
  RAISE NOTICE 'identity contract passed (rollback follows)';
END $$;
ROLLBACK;
