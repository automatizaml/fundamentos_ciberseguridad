"""Formato binario sintético y comprobación de invariantes."""
import struct

MAGIC = b"SAD1"
CABECERA = struct.Struct(">4sH")
MAX_BYTES = 120


def crear_registro(texto: str) -> bytes:
    datos = texto.encode("utf-8")
    if len(datos) > MAX_BYTES:
        raise ValueError("texto demasiado largo")
    return CABECERA.pack(MAGIC, len(datos)) + datos


def leer_registro(registro: bytes) -> str:
    if len(registro) < CABECERA.size:
        raise ValueError("cabecera incompleta")
    magic, longitud = CABECERA.unpack_from(registro)
    if magic != MAGIC:
        raise ValueError("identificador de formato incorrecto")
    if longitud > MAX_BYTES:
        raise ValueError("longitud declarada supera límite")
    if len(registro) != CABECERA.size + longitud:
        raise ValueError("longitud real no coincide")
    return registro[CABECERA.size:].decode("utf-8", errors="strict")


def main():
    n = 0x12345678
    print(f"Decimal: {n}; hexadecimal: {n:08x}")
    print("Big endian:", struct.pack(">I", n).hex())
    print("Little endian:", struct.pack("<I", n).hex())
    print("Suma simulada en 8 bits:", (255 + 1) & 0xFF)
    r = crear_registro("á")
    print("Registro:", r.hex())
    print("Texto recuperado:", leer_registro(r))
    try:
        leer_registro(r[:-1])
    except ValueError as e:
        print("Rechazo esperado:", e)


if __name__ == "__main__":
    main()
