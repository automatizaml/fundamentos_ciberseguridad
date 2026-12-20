"""Modelo de traducción virtual (páginas pequeñas) con comprobaciones R/W/X."""
from dataclasses import dataclass

TAM_PAGINA = 16


@dataclass(frozen=True)
class Pagina:
    marco: int
    permisos: str


class Memoria:
    def __init__(self, marcos: int = 8):
        if type(marcos) is not int or not 1 <= marcos <= 256:
            raise ValueError("número de marcos inválido")
        self.bytes = bytearray(marcos * TAM_PAGINA)
        self.tablas: dict[str, dict[int, Pagina]] = {}

    def mapear(self, espacio: str, vpn: int, marco: int, permisos: str) -> None:
        if not espacio or type(vpn) is not int or vpn < 0:
            raise ValueError("espacio o página inválidos")
        if type(marco) is not int or not 0 <= marco < len(self.bytes) // TAM_PAGINA:
            raise ValueError("marco inválido")
        if not permisos or set(permisos) - set("rwx"):
            raise ValueError("permisos inválidos")
        if "w" in permisos and "x" in permisos:
            raise ValueError("política didáctica: no mapear W y X simultáneamente")
        self.tablas.setdefault(espacio, {})[vpn] = Pagina(marco, permisos)

    def traducir(self, espacio: str, va: int, operacion: str) -> int:
        if type(va) is not int or va < 0 or operacion not in ("r", "w", "x"):
            raise ValueError("dirección u operación inválida")
        vpn, offset = divmod(va, TAM_PAGINA)
        pagina = self.tablas.get(espacio, {}).get(vpn)
        if pagina is None:
            raise MemoryError("página no mapeada")
        if operacion not in pagina.permisos:
            raise PermissionError("operación no permitida")
        return pagina.marco * TAM_PAGINA + offset

    def escribir(self, espacio: str, va: int, valor: int) -> None:
        if type(valor) is not int or not 0 <= valor <= 255:
            raise ValueError("dato fuera de 8 bits")
        self.bytes[self.traducir(espacio, va, "w")] = valor

    def leer(self, espacio: str, va: int) -> int:
        return self.bytes[self.traducir(espacio, va, "r")]


def main():
    m = Memoria()
    m.mapear("A", 2, 1, "rw")
    m.mapear("B", 2, 3, "rw")
    va = 2 * TAM_PAGINA + 5
    m.escribir("A", va, 17)
    m.escribir("B", va, 99)
    for e in ("A", "B"):
        print(e, "VA", va, "PA", m.traducir(e, va, "r"), "valor", m.leer(e, va))
    try:
        m.traducir("A", va, "x")
    except PermissionError as e:
        print("Rechazo esperado:", e)


if __name__ == "__main__":
    main()
