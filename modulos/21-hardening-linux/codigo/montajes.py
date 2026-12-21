"""Evalúa metadatos de montajes de fixture, no monta ni desmonta."""
def opciones(texto):
    return frozenset(texto.split(","))
def evaluar(tipo,opt):
    requeridas={"temporal":{"nodev","nosuid","noexec"},"datos":{"nodev","nosuid"}}.get(tipo)
    return bool(requeridas and requeridas<=opciones(opt))
def demo():
    return {"tmp":evaluar("temporal","rw,nodev,nosuid,noexec"),"falta":evaluar("temporal","rw,nodev,nosuid"),
            "datos":evaluar("datos","rw,nodev,nosuid"),"desconocido":evaluar("otro","rw,nodev,nosuid,noexec")}
if __name__=="__main__":print(demo())
