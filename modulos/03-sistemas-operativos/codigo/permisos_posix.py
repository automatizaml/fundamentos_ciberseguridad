"""Modelo de permisos tradicionales y observación de un archivo temporal POSIX."""
import os
from pathlib import Path
import stat
import tempfile


def permite(modo: int, uid_prop: int, gid_prop: int,
            uid: int, grupos: set[int], permiso: str) -> bool:
    """Modelo de modos clásicos: propietario, grupo o resto; sin root ni ACL."""
    if type(modo) is not int or not 0 <= modo <= 0o777:
        raise ValueError("modo inválido (solo 9 bits)")
    if permiso not in {"r", "w", "x"}:
        raise ValueError("permiso inválido")
    if uid == 0:
        raise ValueError("root queda fuera del modelo")
    if uid == uid_prop:
        clase = (modo >> 6) & 7
    elif gid_prop in grupos:
        clase = (modo >> 3) & 7
    else:
        clase = modo & 7
    return bool(clase & {"r": 4, "w": 2, "x": 1}[permiso])


def observar() -> dict:
    if os.name != "posix":
        return {"observado": False, "razon": "requiere POSIX"}
    with tempfile.TemporaryDirectory(prefix="sad-m03-") as d:
        ruta = Path(d) / "registro.txt"
        ruta.write_text("registro de prueba\n", encoding="utf-8")
        ruta.chmod(0o640)
        primero = stat.S_IMODE(ruta.stat().st_mode)
        ruta.chmod(0o600)
        segundo = stat.S_IMODE(ruta.stat().st_mode)
        return {"observado": True, "inicial": oct(primero),
                "final": oct(segundo), "directorio": oct(stat.S_IMODE(Path(d).stat().st_mode))}


if __name__ == "__main__":
    # Identidades ficticias: propietario 1000, grupo 2000, colega 1001, ajeno 1002.
    for nombre, uid, grupos in (("propietario", 1000, {2000}),
                                ("colega", 1001, {2000}), ("ajeno", 1002, {3000})):
        print(nombre, {p: permite(0o640, 1000, 2000, uid, grupos, p) for p in "rwx"})
    print("Metadatos locales:", observar())
