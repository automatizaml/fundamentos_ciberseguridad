"""Backup SQLite real a otra conexión y comparación de contenido."""
def copy(source,destination):
    source.backup(destination)
    return destination.execute("PRAGMA integrity_check").fetchone()[0]=="ok"
