-- PostgreSQL 17. SOLO mediante ejecutar-local.sh en el clúster nuevo, sin TCP.
-- Transacción terminada en rollback: roles NOLOGIN y objetos sintéticos.
\set ON_ERROR_STOP on
BEGIN;
CREATE ROLE lab_owner NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
CREATE ROLE lab_a NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
CREATE ROLE lab_b NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
CREATE ROLE lab_sin NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
CREATE SCHEMA lab18 AUTHORIZATION lab_owner;
REVOKE ALL ON SCHEMA lab18 FROM PUBLIC;
SET LOCAL ROLE lab_owner;
CREATE TABLE lab18.documento (
    tenant text NOT NULL CHECK(tenant IN ('A','B')),
    id integer NOT NULL CHECK(id>0),
    titulo text NOT NULL,
    estado text NOT NULL CHECK(estado IN ('borrador','firmado')),
    version integer NOT NULL DEFAULT 1 CHECK(version>=1),
    PRIMARY KEY(tenant,id)
);
CREATE TABLE lab18.fragmento (
    tenant text NOT NULL,
    documento_id integer NOT NULL,
    id integer NOT NULL,
    texto text NOT NULL,
    PRIMARY KEY(tenant,documento_id,id),
    FOREIGN KEY(tenant,documento_id) REFERENCES lab18.documento(tenant,id)
);
INSERT INTO lab18.documento VALUES
 ('A',1,'O''Reilly y Cía','borrador',1), ('A',2,'Plan 100%','borrador',1),
 ('B',1,'Contrato B','borrador',1), ('B',4,'Exclusivo B','borrador',1);
INSERT INTO lab18.fragmento VALUES ('A',1,1,'documento A'),('B',1,1,'documento B');
-- La autoridad en esta práctica es el rol efectivo, no una variable elegida por la petición.
ALTER TABLE lab18.documento ENABLE ROW LEVEL SECURITY;
ALTER TABLE lab18.documento FORCE ROW LEVEL SECURITY;
ALTER TABLE lab18.fragmento ENABLE ROW LEVEL SECURITY;
ALTER TABLE lab18.fragmento FORCE ROW LEVEL SECURITY;
CREATE POLICY d_a ON lab18.documento TO lab_a USING (tenant='A') WITH CHECK (tenant='A');
CREATE POLICY d_b ON lab18.documento TO lab_b USING (tenant='B') WITH CHECK (tenant='B');
CREATE POLICY f_a ON lab18.fragmento TO lab_a USING (tenant='A') WITH CHECK (tenant='A');
CREATE POLICY f_b ON lab18.fragmento TO lab_b USING (tenant='B') WITH CHECK (tenant='B');
GRANT USAGE ON SCHEMA lab18 TO lab_a,lab_b,lab_sin;
GRANT SELECT,INSERT ON lab18.documento TO lab_a,lab_b;
GRANT UPDATE (titulo,estado,version) ON lab18.documento TO lab_a,lab_b;
GRANT SELECT,INSERT ON lab18.fragmento TO lab_a,lab_b;
GRANT SELECT ON lab18.documento TO lab_sin;
CREATE VIEW lab18.resumen WITH (security_invoker=true) AS
 SELECT tenant,id,estado FROM lab18.documento;
GRANT SELECT ON lab18.resumen TO lab_a,lab_b,lab_sin;
-- No grants DELETE/TRUNCATE, ownership, bypass ni CREATE schema al runtime.
RESET ROLE;
SET LOCAL ROLE lab_a;
-- Pruebas estrictas: DO falla si los oráculos no se cumplen.
DO $$
BEGIN
 IF current_user <> 'lab_a' THEN RAISE EXCEPTION 'rol efectivo'; END IF;
 IF (SELECT count(*) FROM lab18.documento) <> 2 THEN RAISE EXCEPTION 'A total'; END IF;
 IF EXISTS(SELECT 1 FROM lab18.documento WHERE tenant='B') THEN RAISE EXCEPTION 'A ve B'; END IF;
 IF (SELECT count(*) FROM lab18.resumen) <> 2 THEN RAISE EXCEPTION 'vista A'; END IF;
 IF EXISTS(SELECT 1 FROM lab18.fragmento WHERE tenant='B') THEN RAISE EXCEPTION 'fragmento B'; END IF;
 IF has_table_privilege(current_user,'lab18.documento','TRUNCATE') THEN RAISE EXCEPTION 'truncate'; END IF;
 IF has_schema_privilege(current_user,'lab18','CREATE') THEN RAISE EXCEPTION 'create'; END IF;
 IF has_column_privilege(current_user,'lab18.documento','tenant','UPDATE') THEN RAISE EXCEPTION 'tenant mutable'; END IF;
 -- Caso negativo exclusivamente sobre filas ficticias; comprobar SQLSTATE, no texto.
 BEGIN
   INSERT INTO lab18.documento(tenant,id,titulo,estado,version) VALUES('B',8,'fixture','borrador',1);
   RAISE EXCEPTION 'WITH CHECK no denegó';
 EXCEPTION WHEN insufficient_privilege THEN NULL;
 END;
 BEGIN
   INSERT INTO lab18.fragmento VALUES ('A',4,1,'fixture');
   RAISE EXCEPTION 'FK compuesta no denegó';
 EXCEPTION WHEN foreign_key_violation THEN NULL;
 END;
 UPDATE lab18.documento SET estado='firmado',version=version+1
   WHERE tenant='A' AND id=1 AND version=1 AND estado='borrador';
 IF NOT FOUND THEN RAISE EXCEPTION 'actualización propia'; END IF;
 UPDATE lab18.documento SET estado='firmado' WHERE tenant='A' AND id=1 AND version=1;
 IF FOUND THEN RAISE EXCEPTION 'versión obsoleta'; END IF;
 UPDATE lab18.documento SET estado='firmado' WHERE tenant='B' AND id=1;
 IF FOUND THEN RAISE EXCEPTION 'actualización ajena'; END IF;
END $$;
-- SQL PREPARE ilustra parámetros nativos; no equivale a autocomposición en el cliente.
PREPARE lab_buscar(text,integer) AS SELECT id,titulo FROM lab18.documento WHERE tenant=$1 AND id=$2;
EXECUTE lab_buscar('A',1);
EXECUTE lab_buscar('B',1);
DEALLOCATE lab_buscar;
RESET ROLE;
SET LOCAL ROLE lab_b;
DO $$
BEGIN
 IF (SELECT count(*) FROM lab18.documento) <> 2 OR EXISTS(SELECT 1 FROM lab18.documento WHERE tenant='A') THEN
   RAISE EXCEPTION 'B visibilidad';
 END IF;
 IF (SELECT estado FROM lab18.documento WHERE id=1) IS DISTINCT FROM 'borrador' THEN
   RAISE EXCEPTION 'B alterado';
 END IF;
END $$;
RESET ROLE;
SET LOCAL ROLE lab_sin;
DO $$ BEGIN
 IF EXISTS(SELECT 1 FROM lab18.documento) OR EXISTS(SELECT 1 FROM lab18.resumen) THEN
   RAISE EXCEPTION 'ausencia de política no denegó';
 END IF;
END $$;
RESET ROLE;
SET LOCAL ROLE lab_owner;
DO $$ BEGIN
 IF EXISTS(SELECT 1 FROM lab18.documento) THEN RAISE EXCEPTION 'FORCE no aplicado al propietario'; END IF;
END $$;
RESET ROLE;
-- Inspección del clúster de aula, sin volcar filas privadas.
SELECT schemaname,tablename,policyname,roles,cmd FROM pg_policies WHERE schemaname='lab18' ORDER BY tablename,policyname;
SELECT relname,relrowsecurity,relforcerowsecurity FROM pg_class
 JOIN pg_namespace n ON n.oid=relnamespace WHERE n.nspname='lab18' AND relkind='r' ORDER BY relname;
ROLLBACK;
SELECT 'ORACULOS_SQL_COMPLETADOS' AS resultado;
