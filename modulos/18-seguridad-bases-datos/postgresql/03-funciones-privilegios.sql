-- Sólo clúster desechable. Seguridad de funciones y privilegios efectivos.
\set ON_ERROR_STOP on
BEGIN;
CREATE ROLE lab_fn_owner NOLOGIN NOSUPERUSER NOBYPASSRLS;
CREATE ROLE lab_fn_reader NOLOGIN NOSUPERUSER NOBYPASSRLS;
CREATE SCHEMA lab_fn AUTHORIZATION lab_fn_owner;
REVOKE ALL ON SCHEMA lab_fn FROM PUBLIC;
SET LOCAL ROLE lab_fn_owner;
-- La modificación de default privileges para este owner sólo afecta objetos futuros.
ALTER DEFAULT PRIVILEGES REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;
CREATE TABLE lab_fn.dato (id integer PRIMARY KEY, estado text NOT NULL, nota text NOT NULL);
INSERT INTO lab_fn.dato VALUES(1,'borrador','nota ficticia interna');
CREATE FUNCTION lab_fn.resumen(p_id integer) RETURNS text
LANGUAGE sql STABLE SECURITY INVOKER
SET search_path = pg_catalog, lab_fn, pg_temp
AS $$ SELECT estado FROM lab_fn.dato WHERE id = p_id $$;
GRANT USAGE ON SCHEMA lab_fn TO lab_fn_reader;
GRANT SELECT (id,estado) ON lab_fn.dato TO lab_fn_reader;
GRANT EXECUTE ON FUNCTION lab_fn.resumen(integer) TO lab_fn_reader;
RESET ROLE;
SET LOCAL ROLE lab_fn_reader;
DO $$ BEGIN
 IF lab_fn.resumen(1) IS DISTINCT FROM 'borrador' THEN RAISE EXCEPTION 'resumen'; END IF;
 IF lab_fn.resumen(2) IS NOT NULL THEN RAISE EXCEPTION 'ausente'; END IF;
 IF has_column_privilege(current_user,'lab_fn.dato','nota','SELECT') THEN RAISE EXCEPTION 'nota abierta'; END IF;
 IF NOT has_function_privilege(current_user,'lab_fn.resumen(integer)','EXECUTE') THEN RAISE EXCEPTION 'execute'; END IF;
END $$;
RESET ROLE;
-- Revisar únicamente la función propia y ACL.
SELECT n.nspname,p.proname,p.prosecdef,p.proconfig,p.proacl FROM pg_proc p
JOIN pg_namespace n ON n.oid=p.pronamespace WHERE n.nspname='lab_fn' AND p.proname='resumen';
ROLLBACK;
SELECT 'FUNCIONES_COMPLETADAS' AS resultado;
