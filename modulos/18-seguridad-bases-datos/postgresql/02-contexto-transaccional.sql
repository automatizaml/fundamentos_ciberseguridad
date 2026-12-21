-- Sólo clúster propio creado por el wrapper. Modelo runtime confiable.
-- Un GUC personalizado NO es frontera frente a quien pueda ejecutar SQL arbitrario.
\set ON_ERROR_STOP on
BEGIN;
CREATE ROLE lab_ctx_owner NOLOGIN NOSUPERUSER NOBYPASSRLS;
CREATE ROLE lab_ctx_runtime NOLOGIN NOSUPERUSER NOBYPASSRLS;
CREATE SCHEMA lab_ctx AUTHORIZATION lab_ctx_owner;
REVOKE ALL ON SCHEMA lab_ctx FROM PUBLIC;
SET LOCAL ROLE lab_ctx_owner;
CREATE TABLE lab_ctx.item (tenant text NOT NULL, id integer NOT NULL, PRIMARY KEY(tenant,id));
INSERT INTO lab_ctx.item VALUES ('A',1),('A',2),('B',1);
ALTER TABLE lab_ctx.item ENABLE ROW LEVEL SECURITY;
ALTER TABLE lab_ctx.item FORCE ROW LEVEL SECURITY;
-- NULLIF maneja un ajuste custom que queda como cadena vacía después de una transacción.
CREATE POLICY en_ambito ON lab_ctx.item TO lab_ctx_runtime
 USING (tenant = nullif(current_setting('lab18.tenant', true),''))
 WITH CHECK (tenant = nullif(current_setting('lab18.tenant', true),''));
GRANT USAGE ON SCHEMA lab_ctx TO lab_ctx_runtime;
GRANT SELECT ON lab_ctx.item TO lab_ctx_runtime;
RESET ROLE;
COMMIT;
-- A y B representan exclusivamente decisiones de identidad de fixture del servidor.
BEGIN;
SET LOCAL ROLE lab_ctx_runtime;
DO $$ BEGIN
 IF EXISTS(SELECT 1 FROM lab_ctx.item) THEN RAISE EXCEPTION 'sin contexto'; END IF;
END $$;
SELECT set_config('lab18.tenant','A',true);
DO $$ BEGIN
 IF (SELECT count(*) FROM lab_ctx.item) <> 2 OR EXISTS(SELECT 1 FROM lab_ctx.item WHERE tenant='B') THEN RAISE EXCEPTION 'A'; END IF;
END $$;
COMMIT;
BEGIN;
SET LOCAL ROLE lab_ctx_runtime;
DO $$ BEGIN
 IF nullif(current_setting('lab18.tenant',true),'') IS NOT NULL OR EXISTS(SELECT 1 FROM lab_ctx.item) THEN RAISE EXCEPTION 'contexto después de commit'; END IF;
END $$;
SELECT set_config('lab18.tenant','B',true);
DO $$ BEGIN
 IF (SELECT count(*) FROM lab_ctx.item) <> 1 OR EXISTS(SELECT 1 FROM lab_ctx.item WHERE tenant='A') THEN RAISE EXCEPTION 'B'; END IF;
END $$;
ROLLBACK;
BEGIN;
SET LOCAL ROLE lab_ctx_runtime;
DO $$ BEGIN
 IF nullif(current_setting('lab18.tenant',true),'') IS NOT NULL OR EXISTS(SELECT 1 FROM lab_ctx.item) THEN RAISE EXCEPTION 'contexto después de rollback'; END IF;
END $$;
ROLLBACK;
SELECT 'CONTEXTO_TRANSACCIONAL_COMPLETADO' AS resultado;
-- Objetos persistentes sólo dentro del clúster desechable; el wrapper lo elimina.
