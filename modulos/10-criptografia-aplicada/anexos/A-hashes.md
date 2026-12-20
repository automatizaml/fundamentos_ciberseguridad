# Anexo A — Hash, representación, manifiestos y MAC

[Índice](../README.md)

Expresiones ejecutadas con Python 3.12.16, cryptography 50.0.0 cuando corresponde. Desde esta carpeta del módulo, iniciar `PYTHONPATH=codigo python3 -B` (Linux/macOS). Usar solo vectores públicos o datos sintéticos efímeros. Nunca introducir ni imprimir secretos reales. La tabla indica resultados esperados, no garantías universales. Los errores se comprueban individualmente.

Preparación:
```python
import hashlib,hmac,base64,json,unicodedata,io
import sha_traza as sh,integridad as it,mac as ma,representacion as rep
from dataclasses import replace
key=bytes(range(32)) # vector público, no clave real
e=ma.Event(b'A',b'E1',1000,b'demo')
token=ma.tag(key,e)
```

## Representaciones

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `len(b'abc')` | `3` | Longitud bytes ASCII |
| `len('café'.encode('utf-8'))` | `5` | Longitud UTF-8 |
| `'café'.encode().hex()` | `'636166c3a9'` | Bytes Unicode |
| `unicodedata.normalize('NFD','café').encode().hex()` | `'63616665cc81'` | Forma descompuesta |
| `rep.canonical_demo()` | `(True, True, True, True)` | Propiedades Unicode/JSON |
| `len(bytes(32).hex())` | `64` | Hex duplica longitud |
| `len(base64.b64encode(bytes(32)))` | `44` | Sobrecarga Base64 |
| `base64.urlsafe_b64encode(b'\xfb\xff')` | `b'-_8='` | Base64URL |
| `rep.decode64(b'YQ==')` | `b'a'` | Perfil canónico |
| `rep.decode64(b'YR==')` | `ValueError (esperado)` | Rechazo redundante |
| `rep.decode64(b'YQ')` | `ValueError (esperado)` | Rechazo padding ausente |
| `int.from_bytes(b'abc','big')` | `6382179` | Endian grande |
| `int.from_bytes(b'abc','little')` | `6513249` | Endian pequeño |

## Hash y XOF

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `hashlib.sha256(b'abc').hexdigest()` | `'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'` | Vector SHA-256 |
| `hashlib.sha256(b'').hexdigest()` | `'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'` | Hash vacío |
| `hashlib.sha224(b'abc').hexdigest()` | `'23097d223405d8228642a477bda255b32aadbce4bda0b3f7e36c9da7'` | Variante SHA-224 |
| `hashlib.sha512().digest_size` | `64` | Salida en bytes |
| `hashlib.sha512().block_size` | `128` | Bloque de 128 |
| `hashlib.sha256().block_size` | `64` | Bloque de 64 |
| `hashlib.sha256().name` | `'sha256'` | Perfil de biblioteca |
| `hashlib.sha3_256(b'abc').hexdigest()` | `'3a985da74fe225b2045c172d6bd390bd855f086e3e9d525b46bfe24511431532'` | Vector SHA-3 |
| `hashlib.sha3_256().block_size` | `136` | Tasa 136 bytes |
| `hashlib.sha3_384().block_size` | `104` | Tasa SHA3-384 |
| `hashlib.sha3_512().digest_size` | `64` | Salida de 64 bytes |
| `hashlib.shake_128(b'abc').hexdigest(16)` | `'5881092dd818bf5cf8a3ddb793fbcba7'` | XOF 16 bytes |
| `hashlib.shake_128(b'abc').digest(32)[:16]==rep.xof(b'abc',16)` | `True` | Prefijo |
| `hashlib.shake_256(b'abc').hexdigest(16)` | `'483366601360a8771c6863080cc4114d'` | Variante SHAKE256 |
| `rep.xof(b'abc',129)` | `ValueError (esperado)` | Límite modelo |
| `hashlib.sha256(b'a').digest()!=hashlib.sha256(b'A').digest()` | `True` | Mayúscula |
| `hashlib.sha256(b'abc\n').hexdigest()` | `'edeaaff3f1774ad2888673770c6d64097e391bc362d7d6fb34982ddf0efd18cb'` | Nueva línea |
| `hashlib.sha256(b'a'*55).hexdigest()` | `'9f4390f8d30c2dd92ec9f095b65e2b9ae9b0a925a5258e241c9f1e910f734318'` | Frontera un bloque |
| `hashlib.sha256(b'a'*56).hexdigest()` | `'b35439a4ac6f0948b6d6f9e3c6af0f5f590ce20f1bde7090ef7970686ec6738a'` | Dos bloques |
| `hashlib.sha256(b'a'*64).hexdigest()` | `'ffe054fe7ae0cb6dc65c3af9b61d5209f439851db43d0ba5997337df154668eb'` | Bloque lleno y padding |
| `hashlib.sha256(b'abc').copy().hexdigest()==hashlib.sha256(b'abc').hexdigest()` | `True` | Copia estado |
| `hashlib.sha256(b'abc').digest()==bytes.fromhex(hashlib.sha256(b'abc').hexdigest())` | `True` | Hex reversible |

## Traza SHA-256

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `len(sh.padding(b''))` | `64` | Padding vacío |
| `sh.padding(b'abc')[:4].hex()` | `'61626380'` | Bit inicial |
| `sh.padding(b'abc')[-8:].hex()` | `'0000000000000018'` | Longitud BE |
| `sh.padding(b'a'*55)[-9:].hex()` | `'8000000000000001b8'` | Frontera |
| `sh.padding(b'a'*56)` | `ValueError (esperado)` | Rechazo límite |
| `sh.schedule(b'abc')[:3]` | `[1633837952, 0, 0]` | Primeras palabras |
| `hex(sh.schedule(b'abc')[15])` | `'0x18'` | 24 bits |
| `hex(sh.schedule(b'abc')[16])` | `'0x61626380'` | Expansión |
| `hex(sh.schedule(b'abc')[17])` | `'0xf0000'` | Expansión siguiente |
| `len(sh.schedule(b'abc'))` | `64` | 64 palabras |
| `hex(sh.rotr(0x80000001,1))` | `'0xc0000000'` | Rotación |
| `tuple(hex(x) for x in sh.trace(b'abc')[1][0])` | `('0x5d6aebcd', '0x6a09e667', '0xbb67ae85', '0x3c6ef372', '0xfa2a4622', '0x510e527f', '0x9b05688c', '0x1f83d9ab')` | Estado ronda 1 |
| `sh.trace(b'abc')[0]==hashlib.sha256(b'abc').digest()` | `True` | Contraste |
| `all(sh.trace(bytes(n))[0]==hashlib.sha256(bytes(n)).digest() for n in range(56))` | `True` | Longitudes |

## Manifiesto y encuadre

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `it.digest_stream(io.BytesIO(b'abc'),1)` | `(3, 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad')` | Flujo incremental |
| `it.digest_stream(io.BytesIO(b'abc'),3)==it.digest_stream(io.BytesIO(b'abc'),1)` | `True` | Segmentación |
| `it.manifest({'A':b'abc'})` | `{'A': (3, 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad')}` | Manifiesto |
| `it.verify(it.manifest({'A':b'a'}),{'A':b'b'})` | `['A']` | Cambio |
| `it.verify(it.manifest({'A':b'a'}),{})` | `['A']` | Faltante |
| `it.verify(it.manifest({}),{'B':b'a'})` | `['B']` | Añadido |
| `it.manifest({'../x':b'a'})` | `ValueError (esperado)` | No ruta |
| `it.digest_stream(io.BytesIO(b'a'),0)` | `ValueError (esperado)` | Bloque inválido |
| `ma.frame(b'ab',b'c').hex()` | `'0000000261620000000163'` | Prefijos inequívocos |
| `ma.frame(b'a',b'bc').hex()` | `'0000000161000000026263'` | Framing alternativo |
| `ma.frame(b'')!=ma.frame()` | `True` | Vacío no ausente |
| `ma.frame(bytes(4097))` | `ValueError (esperado)` | Límite campo |

## HMAC y receptor

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `ma.formula(b'\x0b'*20,b'Hi There').hex()` | `'b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7'` | Vector RFC 4231 |
| `len(hmac.digest(key,b'demo','sha256'))` | `32` | Etiqueta de 32 |
| `ma.formula(bytes(65),b'demo')==hmac.digest(bytes(65),b'demo','sha256')` | `True` | Clave mayor al bloque |
| `ma.formula(bytes(64),b'demo')==hmac.digest(bytes(64),b'demo','sha256')` | `True` | Clave bloque |
| `hmac.compare_digest(token,ma.tag(key,e))` | `True` | Comparación |
| `hmac.compare_digest(token,ma.tag(key,replace(e,payload=b'cambio')))` | `False` | Cambio contenido |
| `hmac.compare_digest(token,ma.tag(key,replace(e,tenant=b'B')))` | `False` | Tenant |
| `ma.Receiver(key,b'A').accept(e,token,1000)` | `True` | Válido |
| `ma.Receiver(key,b'B').accept(e,token,1000)` | `False` | Tenant rechazado |
| `ma.Receiver(key,b'A').accept(e,token,1061)` | `False` | Expiración |
| `ma.Receiver(key,b'A').accept(e,token[:16],1000)` | `False` | Tag truncado |
| `ma.Receiver(key,b'A').accept(e,token,939)` | `False` | Futuro |

**Total: 73 expresiones evaluadas.** No se contabilizan como tests independientes de la suite.
