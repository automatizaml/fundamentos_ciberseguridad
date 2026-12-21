"""CSP de aula sin scripts; variante de nonce aleatorio por respuesta, no imprime valor."""
import secrets
ESTATICA="default-src 'none'; base-uri 'none'; object-src 'none'; frame-ancestors 'none'; form-action 'self'; style-src 'self'; img-src 'self'"
def estatica():return ESTATICA
def dinamica():
    nonce=secrets.token_urlsafe(24)
    return nonce,ESTATICA+"; script-src 'nonce-"+nonce+"'"
def verificar(n,c):
    return isinstance(n,str) and len(n)==32 and all(x.isascii() and (x.isalnum() or x in "-_") for x in n) and c==ESTATICA+"; script-src 'nonce-"+n+"'"
def ejemplo():
    a,p=dinamica();b,q=dinamica()
    return {"estatica":ESTATICA,"nonce_longitud":len(a),"vinculado":verificar(a,p),"repetido":a==b,"otra_politica":p==q}
if __name__=="__main__":print(ejemplo())
