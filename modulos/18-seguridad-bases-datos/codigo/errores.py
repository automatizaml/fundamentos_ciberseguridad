"""Mapeo defensivo de categorías internas; sin emitir mensajes del motor."""
def traducir(codigo):
    if codigo=="40001" or codigo=="40P01":return 503,"REINTENTO_TRANSACCION"
    if codigo=="23505":return 409,"CONFLICTO"
    if codigo=="42501":return 403,"DENEGADO"
    if codigo=="57014":return 503,"CONSULTA_CANCELADA"
    return 500,"ERROR"
def ejemplo():return {c:traducir(c) for c in ("40001","40P01","23505","42501","57014","OTRO")}
if __name__=="__main__":print(ejemplo())
