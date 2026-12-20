"""Perfil JSON pequeño: ASCII, claves únicas, enteros seguros, no floats ni Unicode. NO RFC 8785 completo."""
import json
from hashlib import sha256
def check(x,depth=0):
    if depth>8:raise ValueError('profundidad')
    if x is None or type(x) is bool:return
    if type(x) is int and abs(x)<=2**53-1:return
    if type(x) is str and len(x)<=1024 and all(32<=ord(c)<127 for c in x):return
    if type(x) is list and len(x)<=64:
        for v in x:check(v,depth+1)
        return
    if type(x) is dict and len(x)<=64 and all(type(k) is str for k in x):
        for k,v in x.items():check(k,depth+1);check(v,depth+1)
        return
    raise ValueError('fuera de perfil')
def canonical(x):
    check(x);b=json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')
    if len(b)>8192:raise ValueError('tamaño')
    return b
def unique(pairs):
    d={}
    for k,v in pairs:
        if k in d:raise ValueError('duplicado')
        d[k]=v
    return d
def parse(b):
    if type(b) is not bytes or len(b)>8192:raise ValueError('entrada')
    try:d=json.loads(b.decode('ascii'),object_pairs_hook=unique)
    except (RecursionError,UnicodeError) as e:raise ValueError('JSON') from e
    canonical(d);return d
def frame(domain,*fields):
    if type(domain) is not bytes or not 1<=len(domain)<=64 or len(fields)>16:raise ValueError('dominio/campos')
    items=(domain,)+fields
    if any(type(b) is not bytes or len(b)>65536 for b in items):raise ValueError('campo')
    return b''.join(len(b).to_bytes(4,'big')+b for b in items)
def digest(b):return sha256(b).hexdigest()
if __name__=='__main__':
    print(canonical({'tenant':'A','revision':1}),digest(canonical({'revision':1,'tenant':'A'})))
    print('separación de campos:',frame(b'aula',b'ab',b'c')!=frame(b'aula',b'a',b'bc'))
