"""Modelo de resultado required/requisite/sufficient, no parser PAM."""
def pila(modulos):
    fallo=False
    for control,ok in modulos:
        if control=="requisite" and not ok:return False
        if control=="required" and not ok:fallo=True
        if control=="sufficient" and ok and not fallo:return True
        if control not in {"required","requisite","sufficient"}:return False
    return not fallo and any(ok for _,ok in modulos)
def demo():
    return {"valido":pila([("required",True),("required",True)]),
            "fallo_prev":pila([("required",False),("sufficient",True)]),
            "requisite":pila([("requisite",False),("required",True)]),
            "desconocido":pila([("custom",True)])}
if __name__=="__main__":print(demo())
