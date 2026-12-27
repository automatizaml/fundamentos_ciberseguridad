-- PostgreSQL 17 candidato; ejecutar como admin tras 00-roles, en lab nuevo.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL ROLE lab32_owner;
SET LOCAL search_path=lab32,pg_catalog;
CREATE TABLE tenants(id TEXT PRIMARY KEY);
CREATE TABLE users(id TEXT PRIMARY KEY, tenant TEXT NOT NULL REFERENCES tenants(id),
 login TEXT NOT NULL UNIQUE, password TEXT NOT NULL, role TEXT NOT NULL CHECK(role IN ('reader','editor','manager')),
 enabled INTEGER NOT NULL CHECK(enabled IN (0,1)), UNIQUE(tenant,id));
CREATE TABLE sessions(token_hash TEXT PRIMARY KEY, tenant TEXT NOT NULL, uid TEXT NOT NULL, expires BIGINT NOT NULL,
 revoked INTEGER NOT NULL DEFAULT 0 CHECK(revoked IN (0,1)), FOREIGN KEY(tenant,uid) REFERENCES users(tenant,id));
CREATE TABLE attempts(bucket TEXT PRIMARY KEY, window_start BIGINT NOT NULL, count INTEGER NOT NULL CHECK(count>=0));
CREATE TABLE docs(tenant TEXT NOT NULL REFERENCES tenants(id), id TEXT NOT NULL, owner TEXT NOT NULL,
 purpose TEXT NOT NULL CHECK(purpose IN ('hr','operations')), version INTEGER NOT NULL CHECK(version>0),
 deleted INTEGER NOT NULL DEFAULT 0 CHECK(deleted IN (0,1)), PRIMARY KEY(tenant,id),
 FOREIGN KEY(tenant,owner) REFERENCES users(tenant,id));
CREATE TABLE versions(tenant TEXT NOT NULL, doc TEXT NOT NULL, version INTEGER NOT NULL CHECK(version>0),
 kid TEXT NOT NULL, nonce BYTEA NOT NULL, ct BYTEA NOT NULL, digest TEXT NOT NULL,
 PRIMARY KEY(tenant,doc,version), FOREIGN KEY(tenant,doc) REFERENCES docs(tenant,id));
CREATE TABLE intents(tenant TEXT NOT NULL, id TEXT NOT NULL, actor TEXT NOT NULL, doc TEXT NOT NULL, version INTEGER NOT NULL,
 digest TEXT NOT NULL, created BIGINT NOT NULL, idem TEXT NOT NULL,
 PRIMARY KEY(tenant,id), UNIQUE(tenant,actor,idem),
 FOREIGN KEY(tenant,actor) REFERENCES users(tenant,id),
 FOREIGN KEY(tenant,doc,version) REFERENCES versions(tenant,doc,version));
CREATE TABLE audit(tenant TEXT NOT NULL REFERENCES tenants(id), seq BIGINT NOT NULL, stamp BIGINT NOT NULL,
 actor TEXT NOT NULL, event TEXT NOT NULL, obj TEXT NOT NULL, prev TEXT NOT NULL, hash TEXT NOT NULL,
 PRIMARY KEY(tenant,seq));
CREATE TABLE suppressions(tenant TEXT NOT NULL, doc TEXT NOT NULL, created BIGINT NOT NULL,
 PRIMARY KEY(tenant,doc), FOREIGN KEY(tenant,doc) REFERENCES docs(tenant,id));
CREATE TABLE system_state(id INTEGER PRIMARY KEY CHECK(id=1), status TEXT NOT NULL CHECK(status IN ('LAB_READY','RESTORE_PENDING')));
INSERT INTO system_state VALUES(1,'LAB_READY');
CREATE INDEX idx_sessions_exp ON sessions(expires);
CREATE INDEX idx_docs_purpose ON docs(tenant,purpose,deleted);
REVOKE ALL ON ALL TABLES IN SCHEMA lab32 FROM PUBLIC;
GRANT SELECT ON tenants,users,system_state TO lab32_app;
GRANT SELECT,INSERT,UPDATE,DELETE ON sessions,attempts TO lab32_app;
GRANT SELECT,INSERT,UPDATE ON docs TO lab32_app;
GRANT SELECT,INSERT ON versions,intents,audit,suppressions TO lab32_app;
GRANT INSERT ON tenants,users TO lab32_seed;
-- RLS defensa en profundidad. La conexión de app puede fijar GUC; NO protege frente a SQL arbitrario con esa cuenta.
DO $$
DECLARE tbl text;
BEGIN
  FOREACH tbl IN ARRAY ARRAY['docs','versions','intents','audit','suppressions'] LOOP
    EXECUTE format('ALTER TABLE %I ENABLE ROW LEVEL SECURITY',tbl);
    EXECUTE format('ALTER TABLE %I FORCE ROW LEVEL SECURITY',tbl);
    EXECUTE format('CREATE POLICY tenant_guard ON %I TO lab32_app USING (tenant = nullif(current_setting(''lab32.tenant'',true),'''')) WITH CHECK (tenant = nullif(current_setting(''lab32.tenant'',true),''''))',tbl);
  END LOOP;
END $$;
COMMIT;
