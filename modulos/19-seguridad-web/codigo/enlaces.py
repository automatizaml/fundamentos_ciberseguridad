"""Navegación por identificadores de negocio, no URLs de la petición."""
DESTINOS={"inicio":"/portal","documentos":"/portal/documentos","ayuda":"/portal/ayuda"}
def destino(id):
    if not isinstance(id,str) or id not in DESTINOS:raise ValueError("destino")
    return DESTINOS[id]
def ejemplo():return {k:destino(k) for k in DESTINOS}
if __name__=="__main__":print(ejemplo())
