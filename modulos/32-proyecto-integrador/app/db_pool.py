"""Pool PostgreSQL opcional de laboratorio; no comparte sesiones entre roles.

Usar sólo con DSN LAB32 ya validado por el llamador. No se reintenta una
transacción: ante commit ambiguo el cliente debe resolver por idempotencia.
"""
from contextlib import contextmanager
from .db import Database,Connection

OPTIONS="-c search_path=lab32,pg_catalog -c statement_timeout=5000 -c lock_timeout=3000"
class DatabaseUnavailable(RuntimeError):
    """Fallo cerrado; sin información del driver ni credenciales."""

def reset_session(raw):
    # psycopg_pool entrega una conexión idle. DISCARD ALL no admite transacción.
    # prepare_threshold=None evita inconsistencias con el cache de statements.
    raw.autocommit=True
    try:
        raw.execute("DISCARD ALL",prepare=False)
        raw.execute("SET search_path TO lab32,pg_catalog",prepare=False)
        raw.execute("SET statement_timeout TO 5000",prepare=False)
        raw.execute("SET lock_timeout TO 3000",prepare=False)
    finally:
        raw.autocommit=False

def validate_size(size,timeout):
    if type(size) is not int or not 1<=size<=8:raise ValueError("pool size 1..8")
    if type(timeout) not in (int,float) or not .1<=timeout<=5:raise ValueError("pool timeout .1..5 seconds")

class PooledDatabase(Database):
    """Una instancia por proceso y rol. Apertura/cierre explícitos; bounded wait."""
    def __init__(self,dsn,size=4,timeout=2):
        validate_size(size,timeout)
        super().__init__(dsn=dsn)
        from psycopg.rows import dict_row
        from psycopg import OperationalError
        from psycopg_pool import ConnectionPool,PoolTimeout,PoolClosed,TooManyRequests
        self.errors=(PoolTimeout,PoolClosed,TooManyRequests,OperationalError)
        self.size=size
        self.pool=ConnectionPool(conninfo=dsn,min_size=1,max_size=size,
            timeout=timeout,max_waiting=8,open=False,num_workers=2,
            max_idle=60,max_lifetime=600,reconnect_timeout=10,
            kwargs={"row_factory":dict_row,"connect_timeout":5,"options":OPTIONS,"prepare_threshold":None},
            check=ConnectionPool.check_connection,reset=reset_session)
    def start(self):
        try:self.pool.open(wait=True,timeout=15)
        except self.errors:
            self.pool.close()
            raise DatabaseUnavailable("pool unavailable") from None
        return self
    def close(self):self.pool.close()
    def __enter__(self):return self.start()
    def __exit__(self,*_):self.close()
    @contextmanager
    def tx(self,write=False):
        try:
            with self.pool.connection() as raw:
                yield Connection(raw,True)
        except self.errors:
            # No retry here: a dropped connection at COMMIT may leave an unknown result.
            raise DatabaseUnavailable("pool unavailable") from None
    def stats(self):
        raw=self.pool.get_stats()
        # Allowlist numeric, aggregate-only, never DSN or tenant labels.
        return {k:int(raw.get(k,0)) for k in ("pool_size","pool_available","requests_waiting",
                    "requests_num","requests_queued","requests_errors","connections_num","connections_errors","usage_ms")}
