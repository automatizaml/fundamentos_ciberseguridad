"""Migración transaccional SQLite de aula, sin DDL dirigido por usuario."""
from modelo import preparar
def migrar(c,fallo=False):
    c.execute("BEGIN")
    try:
        c.execute("ALTER TABLE documento ADD COLUMN revision TEXT NOT NULL DEFAULT 'v1'")
        if fallo:raise RuntimeError("pausa de aula")
        c.commit()
    except Exception:c.rollback();raise
def columnas(c):return [f[1] for f in c.execute("PRAGMA table_info(documento)")]
def ejemplo():
    c=preparar()
    try:
        try:migrar(c,True)
        except RuntimeError:pass
        rollback="revision" not in columnas(c)
        migrar(c)
        return {"rollback":rollback,"columna":"revision" in columnas(c),"filas":c.execute("SELECT COUNT(*) FROM documento").fetchone()[0]}
    finally:c.close()
if __name__=="__main__":print(ejemplo())
