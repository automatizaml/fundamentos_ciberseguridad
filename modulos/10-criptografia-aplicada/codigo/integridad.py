"""Manifiesto de objetos sintéticos en memoria y hash incremental."""
import hashlib,hmac,io

def digest_stream(stream,block=4096):
    if type(block) is not int or not 1<=block<=65536:
        raise ValueError("bloque 1..65536")
    h=hashlib.sha256()
    size=0
    for data in iter(lambda:stream.read(block),b''):
        if type(data) is not bytes:
            raise ValueError("flujo binario requerido")
        size+=len(data)
        if size>2**20: raise ValueError("laboratorio limitado a 1MiB")
        h.update(data)
    return size,h.hexdigest()

def manifest(objects):
    if not isinstance(objects,dict) or len(objects)>32:raise ValueError("inventario acotado")
    result={}
    for name,data in sorted(objects.items()):
        if type(name) is not str or not name.isascii() or not name.isalnum() or len(name)>32:
            raise ValueError("identificador simple, no ruta")
        if type(data) is not bytes:raise ValueError("bytes")
        result[name]=digest_stream(io.BytesIO(data))
    return result

def verify(expected,observed):
    current=manifest(observed)
    return sorted(set(expected)^set(current) |
        {k for k in expected.keys()&current.keys() if expected[k]!=current[k]})

if __name__=='__main__':
    originals={'DOC1':b'Contrato de ejemplo','DOC2':b'Anexo sintetico'}
    expected=manifest(originals)
    print('manifiesto',expected)
    print('diferencias',verify(expected,{**originals,'DOC2':b'Anexo cambiado'}))
