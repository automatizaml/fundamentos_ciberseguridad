-- Extensión opt-in, sólo instancia de aula nueva, offline antes de políticas.
-- psql recibe custody_binding del orquestador, nunca de HTTP.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL ROLE lab32_owner;
SET LOCAL search_path=lab32,pg_catalog;
-- FORCE RLS del owner impide comprobar fila a fila: bloquear y verificar como
-- superusuario antes de SET ROLE, desde la sesión administrativa de fixture.
RESET ROLE;
LOCK TABLE history_policy IN ACCESS EXCLUSIVE MODE;
DO $$ BEGIN
 IF (SELECT status FROM system_state WHERE id=1)<>'LAB_READY'
 OR (SELECT array_agg(version ORDER BY version) FROM history_schema) IS DISTINCT FROM ARRAY[1]
 OR EXISTS(SELECT 1 FROM history_policy) THEN RAISE EXCEPTION 'custody fresh gate'; END IF;
END $$;
SET LOCAL ROLE lab32_owner;
CREATE TABLE history_custody(id INTEGER PRIMARY KEY CHECK(id=1),
 binding TEXT NOT NULL CHECK(binding ~ '^dual-s3:[a-f0-9]{32}$'));
INSERT INTO history_custody VALUES(1,:'custody_binding');
REVOKE ALL ON history_custody FROM PUBLIC;
GRANT SELECT ON history_custody TO lab32_app,lab32_worker;
COMMIT;
