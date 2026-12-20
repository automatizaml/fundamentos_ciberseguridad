# Anexo A — Firmas clásicas, representación, PSS, DER y JOSE

Desde la carpeta del módulo, abre PYTHONPATH=codigo python3 -B. Pega la preparación y ejecuta expresiones (o guárdalas en un script propio con el mismo PYTHONPATH). Cada fila fue evaluada en Linux de referencia. Solo fixtures y vectores públicos; no imprimir privadas ni datos de terceros. Salidas de hashes/curvas/longitudes son evidencia observada, no certificación.

```python
from aula import MENSAJE,flip
import firmas as f, pss, ecdsa_formato as ec, edwards as ed, canon, jws
from cryptography.hazmat.primitives.asymmetric.utils import encode_dss_signature
from hashlib import sha256
algs=('RSA-PSS','ECDSA-P256','Ed25519')
keys={a:f.key(a) for a in algs}
sigs={a:f.sign(keys[a],a,MENSAJE) for a in algs}
tok=jws.create(keys['Ed25519'],{'id':'A-1','revision':1})
h,p,s=tok.split(b'.')
```

| Expresión Python | Resultado comprobado | Interpretación |
|---|---|---|
| `f.verify(keys['RSA-PSS'].public_key(),'RSA-PSS',MENSAJE,sigs['RSA-PSS'])` | `True` | Firma correcta |
| `f.verify(keys['RSA-PSS'].public_key(),'RSA-PSS',flip(MENSAJE),sigs['RSA-PSS'])` | `False` | Alteración de mensaje |
| `f.verify(keys['RSA-PSS'].public_key(),'RSA-PSS',MENSAJE,flip(sigs['RSA-PSS']))` | `False` | Alteración de firma |
| `f.verify(f.key('RSA-PSS').public_key(),'RSA-PSS',MENSAJE,sigs['RSA-PSS'])` | `False` | Otra clave |
| `f.verify(keys['RSA-PSS'].public_key(),"none",MENSAJE,sigs['RSA-PSS'])` | `False` | Algoritmo no permitido |
| `f.verify(keys['RSA-PSS'].public_key(),'RSA-PSS',MENSAJE,b"")` | `False` | Firma ausente |
| `f.verify(keys['RSA-PSS'].public_key(),'RSA-PSS',MENSAJE,sigs['RSA-PSS'][:-1])` | `False` | Firma truncada |
| `f.verify(keys['RSA-PSS'].public_key(),'RSA-PSS',b"",sigs['RSA-PSS'])` | `False` | Otro mensaje (vacío) |
| `f.verify(keys['RSA-PSS'].public_key(),'RSA-PSS',MENSAJE,sigs['RSA-PSS']+b"x")` | `False` | Bytes agregados |
| `f.verify(keys['ECDSA-P256'].public_key(),'ECDSA-P256',MENSAJE,sigs['ECDSA-P256'])` | `True` | Firma correcta |
| `f.verify(keys['ECDSA-P256'].public_key(),'ECDSA-P256',flip(MENSAJE),sigs['ECDSA-P256'])` | `False` | Alteración de mensaje |
| `f.verify(keys['ECDSA-P256'].public_key(),'ECDSA-P256',MENSAJE,flip(sigs['ECDSA-P256']))` | `False` | Alteración de firma |
| `f.verify(f.key('ECDSA-P256').public_key(),'ECDSA-P256',MENSAJE,sigs['ECDSA-P256'])` | `False` | Otra clave |
| `f.verify(keys['ECDSA-P256'].public_key(),"none",MENSAJE,sigs['ECDSA-P256'])` | `False` | Algoritmo no permitido |
| `f.verify(keys['ECDSA-P256'].public_key(),'ECDSA-P256',MENSAJE,b"")` | `False` | Firma ausente |
| `f.verify(keys['ECDSA-P256'].public_key(),'ECDSA-P256',MENSAJE,sigs['ECDSA-P256'][:-1])` | `False` | Firma truncada |
| `f.verify(keys['ECDSA-P256'].public_key(),'ECDSA-P256',b"",sigs['ECDSA-P256'])` | `False` | Otro mensaje (vacío) |
| `f.verify(keys['ECDSA-P256'].public_key(),'ECDSA-P256',MENSAJE,sigs['ECDSA-P256']+b"x")` | `False` | Bytes agregados |
| `f.verify(keys['Ed25519'].public_key(),'Ed25519',MENSAJE,sigs['Ed25519'])` | `True` | Firma correcta |
| `f.verify(keys['Ed25519'].public_key(),'Ed25519',flip(MENSAJE),sigs['Ed25519'])` | `False` | Alteración de mensaje |
| `f.verify(keys['Ed25519'].public_key(),'Ed25519',MENSAJE,flip(sigs['Ed25519']))` | `False` | Alteración de firma |
| `f.verify(f.key('Ed25519').public_key(),'Ed25519',MENSAJE,sigs['Ed25519'])` | `False` | Otra clave |
| `f.verify(keys['Ed25519'].public_key(),"none",MENSAJE,sigs['Ed25519'])` | `False` | Algoritmo no permitido |
| `f.verify(keys['Ed25519'].public_key(),'Ed25519',MENSAJE,b"")` | `False` | Firma ausente |
| `f.verify(keys['Ed25519'].public_key(),'Ed25519',MENSAJE,sigs['Ed25519'][:-1])` | `False` | Firma truncada |
| `f.verify(keys['Ed25519'].public_key(),'Ed25519',b"",sigs['Ed25519'])` | `False` | Otro mensaje (vacío) |
| `f.verify(keys['Ed25519'].public_key(),'Ed25519',MENSAJE,sigs['Ed25519']+b"x")` | `False` | Bytes agregados |
| `len(sigs["RSA-PSS"])` | `256` | Firma módulo 2048 |
| `8<=len(sigs["ECDSA-P256"])<=72` | `True` | DER variable |
| `len(sigs["Ed25519"])` | `64` | Representación fija |
| `pss.inspect(keys["RSA-PSS"].public_key(),MENSAJE,sigs["RSA-PSS"])` | `True` | EMSA-PSS estructura |
| `pss.inspect(keys["RSA-PSS"].public_key(),flip(MENSAJE),sigs["RSA-PSS"])` | `False` | H de mensaje no coincide |
| `pss.inspect(keys["RSA-PSS"].public_key(),MENSAJE,sigs["RSA-PSS"][:-1])` | `False` | Longitud de firma |
| `keys["RSA-PSS"].public_key().key_size` | `2048` | Bits módulo |
| `keys["ECDSA-P256"].public_key().curve.name` | `'secp256r1'` | Curva del perfil |
| `len(ec.raw(sigs["ECDSA-P256"]))` | `64` | r y s 32 octetos |
| `ec.der(ec.raw(sigs["ECDSA-P256"]))==sigs["ECDSA-P256"]` | `True` | Roundtrip DER |
| `ec.raw(encode_dss_signature(1,1)).hex()` | `'00000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000001'` | Formato de valores ilustrativos (no firma) |
| `encode_dss_signature(128,128).hex()` | `'30080202008002020080'` | INTEGER positivo requiere cero |
| `ec.der(bytes(64))` | `ValueError (rechazo)` | r=s=0 fuera de rango |
| `ec.der(bytes(63))` | `ValueError (rechazo)` | longitud raw inválida |
| `ec.raw(encode_dss_signature(ec.N,1))` | `ValueError (rechazo)` | orden correcto distinto de p |
| `ed.demo()` | `(True, True, True, False)` | Vector público RFC 8032 |
| `len(ed.PUB)` | `32` | Pública del vector |
| `len(ed.SIG)` | `64` | Firma del vector |
| `f.sign(keys["Ed25519"],"Ed25519",MENSAJE)==sigs["Ed25519"]` | `True` | Determinismo variante pura |
| `pss.mgf(b"aula",33)[:32]==sha256(b"aula"+bytes(4)).digest()` | `True` | MGF1 primer bloque |
| `pss.mgf(b"aula",33)[32:]==sha256(b"aula"+bytes.fromhex("00000001")).digest()[:1]` | `True` | MGF1 segundo bloque |
| `len(pss.mgf(b"publico",0))` | `0` | Longitud de máscara, límite de aula |
| `len(pss.mgf(b"publico",1))` | `1` | Longitud de máscara, límite de aula |
| `len(pss.mgf(b"publico",16))` | `16` | Longitud de máscara, límite de aula |
| `len(pss.mgf(b"publico",32))` | `32` | Longitud de máscara, límite de aula |
| `len(pss.mgf(b"publico",33))` | `33` | Longitud de máscara, límite de aula |
| `len(pss.mgf(b"publico",64))` | `64` | Longitud de máscara, límite de aula |
| `len(pss.mgf(b"publico",128))` | `128` | Longitud de máscara, límite de aula |
| `len(pss.mgf(b"publico",223))` | `223` | Longitud de máscara, límite de aula |
| `len(pss.mgf(b"publico",351))` | `351` | Longitud de máscara, límite de aula |
| `len(pss.mgf(b"publico",1024))` | `1024` | Longitud de máscara, límite de aula |
| `len(pss.mgf(b"publico",1025))` | `ValueError (rechazo)` | Longitud de máscara, límite de aula |
| `canon.canonical({'z': 2, 'a': 1})` | `b'{"a":1,"z":2}'` | Perfil canónico permitido o rechazo |
| `canon.canonical({'bool': True, 'null': None})` | `b'{"bool":true,"null":null}'` | Perfil canónico permitido o rechazo |
| `canon.canonical([1, 'aula', False])` | `b'[1,"aula",false]'` | Perfil canónico permitido o rechazo |
| `canon.canonical({'empty': []})` | `b'{"empty":[]}'` | Perfil canónico permitido o rechazo |
| `canon.canonical({'v': 9007199254740991})` | `b'{"v":9007199254740991}'` | Perfil canónico permitido o rechazo |
| `canon.canonical({'v': 9007199254740992})` | `ValueError (rechazo)` | Perfil canónico permitido o rechazo |
| `canon.canonical({'f': 1.25})` | `ValueError (rechazo)` | Perfil canónico permitido o rechazo |
| `canon.canonical({1: 'error'})` | `ValueError (rechazo)` | Perfil canónico permitido o rechazo |
| `canon.canonical({'u': 'á'})` | `ValueError (rechazo)` | Perfil canónico permitido o rechazo |
| `canon.parse(b' {"a": 1} ')` | `{'a': 1}` | Análisis JSON de perfil |
| `canon.parse(b'{"a":1,"a":2}')` | `ValueError (rechazo)` | Análisis JSON de perfil |
| `canon.parse(b'{"a":NaN}')` | `ValueError (rechazo)` | Análisis JSON de perfil |
| `canon.parse(b'{"a":1.2}')` | `ValueError (rechazo)` | Análisis JSON de perfil |
| `canon.parse(b'{"a":9007199254740992}')` | `ValueError (rechazo)` | Análisis JSON de perfil |
| `canon.parse(b'{"a":true}')` | `{'a': True}` | Análisis JSON de perfil |
| `canon.parse(b'{"s":"\\u0061"}')` | `{'s': 'a'}` | Análisis JSON de perfil |
| `canon.parse(b'{"a":1} extra')` | `JSONDecodeError (rechazo)` | Análisis JSON de perfil |
| `jws.b64(b'AB')` | `b'QUI'` | base64url sin padding |
| `jws.un64(jws.b64(b'AB'))==b'AB'` | `True` | Roundtrip de octetos públicos |
| `jws.b64(b'abc')` | `b'YWJj'` | base64url sin padding |
| `jws.un64(jws.b64(b'abc'))==b'abc'` | `True` | Roundtrip de octetos públicos |
| `jws.b64(b'\x00\xff')` | `b'AP8'` | base64url sin padding |
| `jws.un64(jws.b64(b'\x00\xff'))==b'\x00\xff'` | `True` | Roundtrip de octetos públicos |
| `jws.b64(b'')` | `b''` | base64url sin padding |
| `jws.un64(jws.b64(b''))==b''` | `True` | Roundtrip de octetos públicos |
| `jws.b64(b'aula')` | `b'YXVsYQ'` | base64url sin padding |
| `jws.un64(jws.b64(b'aula'))==b'aula'` | `True` | Roundtrip de octetos públicos |
| `jws.un64(b'YR')` | `ValueError (rechazo)` | Canonicalidad y alfabeto |
| `jws.un64(b'YQ=')` | `ValueError (rechazo)` | Canonicalidad y alfabeto |
| `jws.un64(b'YQ==')` | `ValueError (rechazo)` | Canonicalidad y alfabeto |
| `jws.un64(b'!')` | `ValueError (rechazo)` | Canonicalidad y alfabeto |
| `jws.un64(b'YQ')` | `b'a'` | Canonicalidad y alfabeto |
| `jws.un64(b'a')` | `ValueError (rechazo)` | Canonicalidad y alfabeto |
| `jws.HEADER` | `{'alg': 'Ed25519', 'kid': 'aula-1'}` | Perfil JOSE alg completo RFC 9864 |
| `jws.check(keys["Ed25519"].public_key(),tok)` | `True` | JWS correcto |
| `jws.check(keys["Ed25519"].public_key(),tok+b".")` | `False` | Segmento sobrante |
| `jws.check(keys["Ed25519"].public_key(),tok+b"=")` | `False` | Padding rechazado |
| `jws.check(f.key("Ed25519").public_key(),tok)` | `False` | Clave externa |
| `jws.check(keys["Ed25519"].public_key(),h+b"."+jws.b64(b"otro")+b"."+s)` | `False` | Payload sustituido |
| `canon.frame(b"d",b"ab",b"c")!=canon.frame(b"d",b"a",b"bc")` | `True` | Framing inequívoco |
| `canon.frame(b"d",b"a")!=canon.frame(b"e",b"a")` | `True` | Separación de dominios |
| `canon.digest(b"aula")` | `'ab4e5dc87a2edbd60a43c3402a4ebcdbf7e123e92de5ca6493411e65a38e85a6'` | Hash público de aula |

**Total: 101 expresiones evaluadas.** Los rechazos forman parte de la evidencia. No alteres validaciones para evitar excepciones.
