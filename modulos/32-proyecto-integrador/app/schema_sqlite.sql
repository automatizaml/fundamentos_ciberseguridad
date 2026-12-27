PRAGMA foreign_keys=ON;
CREATE TABLE tenants(id TEXT PRIMARY KEY);
CREATE TABLE users(id TEXT PRIMARY KEY, tenant TEXT NOT NULL REFERENCES tenants(id),
 login TEXT NOT NULL UNIQUE, password TEXT NOT NULL, role TEXT NOT NULL CHECK(role IN ('reader','editor','manager')),
 enabled INTEGER NOT NULL CHECK(enabled IN (0,1)), UNIQUE(tenant,id));
CREATE TABLE sessions(token_hash TEXT PRIMARY KEY, tenant TEXT NOT NULL, uid TEXT NOT NULL, expires INTEGER NOT NULL,
 revoked INTEGER NOT NULL DEFAULT 0 CHECK(revoked IN (0,1)), FOREIGN KEY(tenant,uid) REFERENCES users(tenant,id));
CREATE TABLE attempts(bucket TEXT PRIMARY KEY, window_start INTEGER NOT NULL, count INTEGER NOT NULL CHECK(count>=0));
CREATE TABLE docs(tenant TEXT NOT NULL REFERENCES tenants(id), id TEXT NOT NULL, owner TEXT NOT NULL,
 purpose TEXT NOT NULL CHECK(purpose IN ('hr','operations')), version INTEGER NOT NULL CHECK(version>0),
 deleted INTEGER NOT NULL DEFAULT 0 CHECK(deleted IN (0,1)), PRIMARY KEY(tenant,id),
 FOREIGN KEY(tenant,owner) REFERENCES users(tenant,id));
CREATE TABLE versions(tenant TEXT NOT NULL, doc TEXT NOT NULL, version INTEGER NOT NULL CHECK(version>0),
 kid TEXT NOT NULL, nonce BLOB NOT NULL, ct BLOB NOT NULL, digest TEXT NOT NULL,
 PRIMARY KEY(tenant,doc,version), FOREIGN KEY(tenant,doc) REFERENCES docs(tenant,id));
CREATE TABLE intents(tenant TEXT NOT NULL, id TEXT NOT NULL, actor TEXT NOT NULL, doc TEXT NOT NULL, version INTEGER NOT NULL,
 digest TEXT NOT NULL, created INTEGER NOT NULL, idem TEXT NOT NULL,
 PRIMARY KEY(tenant,id), UNIQUE(tenant,actor,idem),
 FOREIGN KEY(tenant,actor) REFERENCES users(tenant,id),
 FOREIGN KEY(tenant,doc,version) REFERENCES versions(tenant,doc,version));
CREATE TABLE audit(tenant TEXT NOT NULL REFERENCES tenants(id), seq INTEGER NOT NULL, stamp INTEGER NOT NULL,
 actor TEXT NOT NULL, event TEXT NOT NULL, obj TEXT NOT NULL, prev TEXT NOT NULL, hash TEXT NOT NULL,
 PRIMARY KEY(tenant,seq));
CREATE TABLE suppressions(tenant TEXT NOT NULL, doc TEXT NOT NULL, created INTEGER NOT NULL,
 PRIMARY KEY(tenant,doc), FOREIGN KEY(tenant,doc) REFERENCES docs(tenant,id));
CREATE TABLE system_state(id INTEGER PRIMARY KEY CHECK(id=1), status TEXT NOT NULL CHECK(status IN ('LAB_READY','RESTORE_PENDING')));
INSERT INTO system_state VALUES(1,'LAB_READY');
CREATE INDEX idx_sessions_exp ON sessions(expires);
CREATE INDEX idx_docs_purpose ON docs(tenant,purpose,deleted);
