"""Verifica un ZIP de aula sólo en memoria: no extrae ni admite rutas libres."""
import io,zipfile,hashlib
PERMITIDOS={"documento.txt","indice.txt"}
def construir(datos):
    if type(datos) is not dict or set(datos)-PERMITIDOS or not datos:raise ValueError("miembros")
    b=io.BytesIO()
    with zipfile.ZipFile(b,"w",compression=zipfile.ZIP_STORED) as z:
        for k,v in sorted(datos.items()):
            if type(v) is not bytes or not 1<=len(v)<=1024:raise ValueError("tamaño")
            i=zipfile.ZipInfo(k,(2000,1,1,0,0,0));z.writestr(i,v)
    return b.getvalue()
def inspeccionar(blob):
    if type(blob) is not bytes or len(blob)>4096:return None
    try:
        with zipfile.ZipFile(io.BytesIO(blob)) as z:
            infos=z.infolist();nombres={i.filename for i in infos}
            if not infos or len(infos)>2 or len(nombres)!=len(infos) or nombres-PERMITIDOS:return None
            if any(i.compress_type!=zipfile.ZIP_STORED or i.file_size>1024 or i.file_size<1 or i.compress_size!=i.file_size or i.is_dir() or i.flag_bits&1 for i in infos):return None
            if sum(i.file_size for i in infos)>2048:return None
            return {i.filename:hashlib.sha256(z.read(i)).hexdigest() for i in infos}
    except (zipfile.BadZipFile,RuntimeError,OSError,ValueError):return None
def ejemplo():
    b=construir({"documento.txt":b"texto aula","indice.txt":b"1"})
    return {"miembros":sorted(inspeccionar(b)),"bytes":len(b),"determinista":b==construir({"indice.txt":b"1","documento.txt":b"texto aula"}),"invalido":inspeccionar(b"no es zip")}
if __name__=="__main__":print(ejemplo())
