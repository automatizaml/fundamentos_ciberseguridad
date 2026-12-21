"""Base de aula en memoria. No acepta DSN o rutas externas."""
import sqlite3

def preparar():
    c = sqlite3.connect(":memory:", isolation_level=None)
    c.execute("PRAGMA foreign_keys=ON")
    c.executescript("""
    CREATE TABLE tenant (id TEXT PRIMARY KEY) STRICT;
    CREATE TABLE documento (
      tenant TEXT NOT NULL REFERENCES tenant(id),
      id INTEGER NOT NULL CHECK(id>0),
      titulo TEXT NOT NULL CHECK(length(titulo) BETWEEN 1 AND 80),
      estado TEXT NOT NULL CHECK(estado IN ('borrador','firmado')),
      version INTEGER NOT NULL CHECK(version>=1),
      PRIMARY KEY(tenant,id)
    ) STRICT;
    CREATE TABLE fragmento (
      tenant TEXT NOT NULL, documento_id INTEGER NOT NULL,
      id INTEGER NOT NULL CHECK(id>0), texto TEXT NOT NULL,
      PRIMARY KEY(tenant,documento_id,id),
      FOREIGN KEY(tenant,documento_id) REFERENCES documento(tenant,id)
    ) STRICT;
    CREATE TABLE evento (
      tenant TEXT NOT NULL, id INTEGER NOT NULL, version INTEGER NOT NULL,
      tipo TEXT NOT NULL CHECK(tipo IN ('firma')),
      PRIMARY KEY(tenant,id,version),
      FOREIGN KEY(tenant,id) REFERENCES documento(tenant,id)
    ) STRICT;
    INSERT INTO tenant VALUES ('A'),('B');
    INSERT INTO documento VALUES
      ('A',1,'O''Reilly y Cía','borrador',1),
      ('A',2,'Plan 100%','borrador',1),
      ('A',3,'Plan_2026','firmado',2),
      ('B',1,'Contrato B','borrador',1),
      ('B',4,'Exclusivo B','borrador',1);
    INSERT INTO fragmento VALUES
      ('A',1,1,'seguridad documento'),
      ('A',2,1,'plan presupuesto'),
      ('B',1,1,'seguridad documento presupuesto'),
      ('B',4,1,'documento exclusivo');
    """)
    return c

def ejemplo():
    c=preparar()
    try:
        return {"filas":c.execute("SELECT tenant,count(*) FROM documento GROUP BY tenant ORDER BY tenant").fetchall(),
                "fk":c.execute("PRAGMA foreign_keys").fetchone()[0]}
    finally:c.close()
if __name__=="__main__":print(ejemplo())
