-- Fixture PG propio, offline, después de base backup y scrub. Las claves no entran a SQL.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL ROLE lab32_owner;
SET LOCAL search_path=lab32,pg_catalog;
CREATE TABLE history_crypto(id INTEGER PRIMARY KEY CHECK(id=1),
 generation INTEGER NOT NULL CHECK(generation BETWEEN 1 AND 16),
 anchor TEXT NOT NULL CHECK(anchor ~ '^[a-f0-9]{64}$'));
INSERT INTO history_crypto VALUES(1,1,:'crypto_anchor');
REVOKE ALL ON history_crypto FROM PUBLIC;
GRANT SELECT ON history_crypto TO lab32_app,lab32_worker;
COMMIT;
