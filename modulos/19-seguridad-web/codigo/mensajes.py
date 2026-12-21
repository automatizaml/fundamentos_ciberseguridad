"""Contrato receptor postMessage simulado, sin navegador ni iframes."""
ORIGEN="https://visor.lab.test"
def recibir(origen,fuente,esperada,msg):
    if origen!=ORIGEN or esperada is None or fuente is not esperada or type(msg) is not dict:return None
    if set(msg)!={"tipo","id"} or msg["tipo"]!="visor-listo" or type(msg["id"]) is not int or not 1<=msg["id"]<=99:return None
    return {"tipo":"visor-listo","id":msg["id"]}
def ejemplo():
    f=object();m={"tipo":"visor-listo","id":1}
    return {"ok":recibir(ORIGEN,f,f,m),"otro_origen":recibir("https://otro.lab.test",f,f,m),"otra_ventana":recibir(ORIGEN,object(),f,m)}
if __name__=="__main__":print(ejemplo())
