"""Modelo reducido de evaluación de ACE ordenadas. No es AccessCheck de Windows."""
from dataclasses import dataclass

DERECHOS = frozenset({"leer", "escribir", "borrar"})


@dataclass(frozen=True)
class ACE:
    sujeto: str
    efecto: str
    derechos: frozenset[str]


def autoriza(sujetos: set[str], solicitud: set[str], dacl: list[ACE] | None) -> bool:
    """Sin mapeo de derechos genéricos, herencia, privilegios ni tipos especiales."""
    if not solicitud or not solicitud <= DERECHOS:
        raise ValueError("derechos solicitados inválidos")
    if dacl is None:
        # DACL nula: ausencia de restricción discrecional en este modelo.
        return True
    for ace in dacl:
        if ace.efecto not in {"permitir", "denegar"} or not ace.derechos or not ace.derechos <= DERECHOS:
            raise ValueError("ACE inválida")
    pendientes = set(solicitud)
    for ace in dacl:
        if ace.sujeto not in sujetos:
            continue
        interseccion = pendientes & ace.derechos
        if ace.efecto == "denegar" and interseccion:
            return False
        if ace.efecto == "permitir":
            pendientes -= interseccion
        if not pendientes:
            return True
    return False


if __name__ == "__main__":
    usuario = {"Ana", "Lectores"}
    reglas = [
        ACE("Ana", "denegar", frozenset({"escribir"})),
        ACE("Lectores", "permitir", frozenset({"leer", "escribir"})),
    ]
    print("Lectura:", autoriza(usuario, {"leer"}, reglas))
    print("Escritura:", autoriza(usuario, {"escribir"}, reglas))
    print("Ambas:", autoriza(usuario, {"leer", "escribir"}, reglas))
    print("DACL vacía:", autoriza(usuario, {"leer"}, []))
