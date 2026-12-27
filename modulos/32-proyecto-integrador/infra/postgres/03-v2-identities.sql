-- Migración v1 -> v2, ejecutar UNA VEZ como operador DBA en base lab32 aislada.
-- Runtime detenido, backup verificado. Transacción única, falla cerrada si ya se aplicó.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL ROLE lab32_owner;
SET LOCAL search_path=lab32,pg_catalog;
ALTER TABLE users ADD COLUMN revision INTEGER NOT NULL DEFAULT 1 CHECK(revision>=1);
CREATE INDEX idx_users_tenant ON users(tenant,login);
CREATE INDEX idx_sessions_uid ON sessions(tenant,uid,revoked,expires);
CREATE TABLE schema_migrations(version INTEGER PRIMARY KEY CHECK(version>0));
INSERT INTO schema_migrations VALUES(1),(2);
REVOKE ALL ON schema_migrations FROM PUBLIC;
GRANT SELECT ON schema_migrations TO lab32_app;
-- SELECT global necesario ANTES de conocer tenant (login/sesión).
-- No se concede UPDATE de password, id, tenant ni login ni DELETE.
GRANT INSERT(id,tenant,login,password,role,enabled) ON users TO lab32_app;
GRANT UPDATE(role,enabled,revision) ON users TO lab32_app;
-- RLS por operación: SELECT no garantiza secreto entre tenants a nivel de SQL;
-- el backend debe acotar consultas y la cuenta runtime NO es una frontera frente a SQL arbitrario.
ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE users FORCE ROW LEVEL SECURITY;
CREATE POLICY auth_read ON users FOR SELECT TO lab32_app USING (true);
CREATE POLICY seed_write ON users FOR INSERT TO lab32_seed WITH CHECK (true);
CREATE POLICY tenant_user_insert ON users FOR INSERT TO lab32_app WITH CHECK (
 tenant = nullif(current_setting('lab32.tenant',true),'')
 AND role IN ('reader','editor') AND enabled=1 AND revision=1
 AND login LIKE tenant || '-user-%'
);
CREATE POLICY tenant_user_update ON users FOR UPDATE TO lab32_app USING (
 tenant = nullif(current_setting('lab32.tenant',true),'') AND role IN ('reader','editor')
) WITH CHECK (
 tenant = nullif(current_setting('lab32.tenant',true),'') AND role IN ('reader','editor')
);
COMMIT;
