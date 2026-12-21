"""Contrato de descarga por objeto autorizado, contenido fijo sintético."""
from acceso import obtener
def entregar(sujeto,tenant,id):
    d=obtener(sujeto,tenant,id,"leer")
    if d is None:return 404,{"Cache-Control":"no-store"},b""
    h={"Content-Type":"application/octet-stream","Content-Disposition":f'attachment; filename="documento-{d.id}.bin"',
       "X-Content-Type-Options":"nosniff","Cache-Control":"private, no-store"}
    return 200,h,("Documento de aula "+d.titulo).encode()
def ejemplo():
    status,h,b=entregar("ana","A",1)
    return {"status":status,"cabeceras":h,"bytes":len(b),"ajeno":entregar("ana","B",1)[0]}
if __name__=="__main__":print(ejemplo())
