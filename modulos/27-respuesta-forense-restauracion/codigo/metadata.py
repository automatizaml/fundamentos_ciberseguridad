"""Metadatos de fichero propio, no inventario del sistema."""
from pathlib import Path
import stat
def inspect(path):
    info=Path(path).lstat()
    if not stat.S_ISREG(info.st_mode): raise ValueError("not regular")
    return {"size":info.st_size,"mtime_ns":info.st_mtime_ns,"ctime_ns":info.st_ctime_ns,"mode":stat.S_IMODE(info.st_mode)}
