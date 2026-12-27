"""Adaptadores explícitos: SQLite probado y PostgreSQL candidato no validado aquí."""
from contextlib import contextmanager
import sqlite3
from pathlib import Path

class Connection:
    def __init__(self, raw, pg=False):
        self.raw,self.pg=raw,pg
    def execute(self, sql, params=()):
        # Únicamente SQL estático controlado por aplicación; ninguna consulta externa.
        return self.raw.execute(sql.replace("?","%s") if self.pg else sql,params)
    def one(self, sql, params=()):
        return self.execute(sql,params).fetchone()
    def all(self, sql, params=()):
        return self.execute(sql,params).fetchall()
    def tenant(self, tenant, write=False):
        if self.pg:
            self.execute("SELECT set_config('lab32.tenant',?,true)",(tenant,))
            if write:
                self.execute("SELECT pg_advisory_xact_lock(hashtextextended(?,0))",("tenant:"+tenant,))
    def lock_user(self, uid):
        if self.pg:
            self.execute("SELECT pg_advisory_xact_lock(hashtextextended(?,0))",("user:"+uid,))

class Database:
    def __init__(self, sqlite_path=None, dsn=None):
        if (sqlite_path is None)==(dsn is None): raise ValueError("elegir un backend")
        self.path=Path(sqlite_path) if sqlite_path is not None else None
        self.dsn=dsn
    @contextmanager
    def tx(self, write=False):
        pg=self.dsn is not None
        if pg:
            import psycopg
            from psycopg.rows import dict_row
            raw=psycopg.connect(self.dsn,row_factory=dict_row,connect_timeout=5,
                options="-c search_path=lab32,pg_catalog -c statement_timeout=5000 -c lock_timeout=3000")
        else:
            # URI mode=rw prevents silently creating an empty DB on typo.
            raw=sqlite3.connect(self.path.resolve().as_uri()+"?mode=rw",uri=True,isolation_level=None,timeout=5)
            raw.row_factory=sqlite3.Row
        try:
            if not pg:
                raw.execute("PRAGMA foreign_keys=ON")
                raw.execute("BEGIN IMMEDIATE" if write else "BEGIN")
            yield Connection(raw,pg)
            raw.commit()
        except BaseException:
            raw.rollback()
            raise
        finally:
            raw.close()

def init_sqlite(path):
    import os
    p=Path(path)
    fd=os.open(p,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600); os.close(fd)
    try:
        with sqlite3.connect(p) as raw:
            raw.execute("PRAGMA journal_mode=WAL")
            raw.executescript(Path(__file__).with_name("schema_sqlite.sql").read_text())
        from .migrations import migrate_sqlite
        migrate_sqlite(p)
    except BaseException:
        # No destructive cleanup: mark as failed and preserve for inspection.
        raise
