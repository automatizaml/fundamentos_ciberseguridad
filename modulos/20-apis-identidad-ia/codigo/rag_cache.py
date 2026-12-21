"""Clave de caché incluye identidad y versión de ACL; ejemplo secuencial."""
import hashlib,json
def clave(tenant,sujeto,version,corpus,consulta):
    return hashlib.sha256(json.dumps([tenant,sujeto,version,corpus,consulta],separators=(",",":")).encode()).hexdigest()
def demo():
    a=clave("A","u1",1,"docs-v1","contrato")
    return {"estable":a==clave("A","u1",1,"docs-v1","contrato"),
            "otro_tenant":a!=clave("B","u1",1,"docs-v1","contrato"),
            "otro_sujeto":a!=clave("A","u2",1,"docs-v1","contrato"),
            "revocacion":a!=clave("A","u1",2,"docs-v1","contrato")}
if __name__=="__main__":print(demo())
