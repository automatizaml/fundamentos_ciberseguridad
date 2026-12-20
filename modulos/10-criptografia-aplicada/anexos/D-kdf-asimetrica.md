# Anexo D — KDF, contraseñas, RSA y X25519

[Índice](../README.md)

Expresiones ejecutadas con Python 3.12.16, cryptography 50.0.0 cuando corresponde. Desde esta carpeta del módulo, iniciar `PYTHONPATH=codigo python3 -B` (Linux/macOS). Usar solo vectores públicos o datos sintéticos efímeros. Nunca introducir ni imprimir secretos reales. La tabla indica resultados esperados, no garantías universales. Los errores se comprueban individualmente.

Preparación:
```python
import kdf as kd,passwords as pw,hibrido_rsa as hr,intercambio as ix,presupuesto as cap
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
from dataclasses import replace
ikm=b'\x0b'*22
salt=bytes(range(13))
info=bytes(range(0xf0,0xfa))
prk=kd.extract(salt,ikm) # vector RFC público
p=b'clave ficticia'
rec=pw.register(p)
a,b=X25519PrivateKey.generate(),X25519PrivateKey.generate()
transcript=ix.context(ix.pub(a),ix.pub(b))
rsapriv=hr.make_key()
hybrid=hr.seal(rsapriv.public_key(),b'A',b'demo')
```

## HKDF público

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `prk.hex()` | `'077709362c2e32df0ddc3f0dc47bba6390b6c73bb50f9c3122ec844ad7c2b3e5'` | PRK RFC |
| `kd.expand(prk,info,42).hex()` | `'3cb25f25faacd57a90434f64d0362f2a2d2d0a90cf1a5a4c5db02d56ecc4c5bf34007208d5b887185865'` | OKM público |
| `kd.expand(prk,info,42)==kd.derive(ikm,salt,info,42)` | `True` | Comparación |
| `len(kd.expand(prk,info,1))` | `1` | Truncamiento |
| `len(kd.expand(prk,info,32))` | `32` | Bloque |
| `len(kd.expand(prk,info,33))` | `33` | Dos bloques |
| `len(kd.expand(prk,info,8160))` | `8160` | Máximo |
| `kd.expand(prk,info,8161)` | `ValueError (esperado)` | Rechazo |
| `kd.expand(prk,info,0)` | `ValueError (esperado)` | Perfil cero |
| `kd.expand(prk[:16],info,32)` | `ValueError (esperado)` | PRK incorrecta |
| `kd.expand(prk,b'A',32)!=kd.expand(prk,b'B',32)` | `True` | Contexto |
| `kd.extract(b'',ikm)==kd.extract(bytes(32),ikm)` | `True` | Sal ausente |
| `kd.extract(b'X',ikm)!=prk` | `True` | Sal distinta |
| `kd.labels(ikm,salt,b'A')[0]!=kd.labels(ikm,salt,b'A')[1]` | `True` | Propósito |
| `kd.labels(ikm,salt,b'A')!=kd.labels(ikm,salt,b'B')` | `True` | Tenant |
| `len(kd.derive(ikm,salt,info,64))` | `64` | Dos bloques |

## Contraseñas sin material sensible visible

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `rec.algorithm` | `'argon2id-v19'` | Versión |
| `rec.memory_kib` | `19456` | KiB |
| `rec.iterations` | `2` | Pasadas |
| `rec.lanes` | `1` | Paralelismo |
| `len(rec.salt)` | `16` | Sal |
| `len(rec.digest)` | `32` | Tag |
| `pw.verify(p,rec)` | `True` | Correcta |
| `pw.verify(b'otra',rec)` | `False` | Incorrecta |
| `pw.verify(p,replace(rec,salt=bytes(0)))` | `ValueError (esperado)` | Sal inválida |
| `pw.verify(p,replace(rec,algorithm='sha256'))` | `ValueError (esperado)` | Perfil no permitido |
| `pw.verify(p,replace(rec,memory_kib=10**12))` | `ValueError (esperado)` | Rechazo memoria extrema |
| `pw.verify(bytes(257),rec)` | `ValueError (esperado)` | Límite de entrada |
| `pw.upgrade(b'otra',rec) is None` | `True` | No migración en fallo |
| `pw.upgrade(p,rec).memory_kib` | `65536` | Nuevo perfil |
| `pw.verify(p,pw.upgrade(p,rec))` | `True` | Nuevo verifica |
| `pw.pbkdf_demo()` | `32` | Longitud PBKDF2 |
| `pw.scrypt_demo()` | `32` | Longitud scrypt, perfil bajo solo aula |
| `128*8*2**14//2**20` | `16` | Memoria scrypt MiB |
| `128*8*2**17//2**20` | `128` | Ejemplo 128 MiB |
| `((32+31)//32)*600000` | `600000` | PBKDF2 un bloque |
| `2*600000` | `1200000` | Dos bloques |
| `cap.memory_slots(2048,1024,65536)` | `16` | Capacidad teórica |

## RSA OAEP

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `hr.capacity(2048)` | `190` | RSA2048 SHA256 |
| `hr.capacity(3072)` | `318` | RSA3072 |
| `hr.capacity(4096)` | `446` | RSA4096 |
| `hr.capacity(2048,64)` | `126` | SHA512 |
| `hr.capacity(2048)-32` | `158` | PS para DEK |
| `len(hybrid.wrapped)` | `256` | RSA ciphertext |
| `len(hybrid.nonce)` | `12` | Nonce |
| `len(hybrid.ct)` | `20` | C y tag |
| `rsapriv.key_size` | `2048` | Bits |
| `rsapriv.public_key().public_numbers().e` | `65537` | Exponente público |
| `hr.unseal(rsapriv,b'A',hybrid)==b'demo'` | `True` | Apertura propia |
| `hr.unseal(rsapriv,b'A',replace(hybrid,wrapped=b''))` | `ValueError (esperado)` | Rechazo tamaño |

## X25519

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `len(ix.pub(a))` | `32` | Pública raw |
| `len(ix.pub(b))` | `32` | Pública B |
| `ix.context(ix.pub(a),ix.pub(b))!=ix.context(ix.pub(b),ix.pub(a))` | `True` | Orden transcript |
| `ix.session(a,ix.pub(b),bytes(32),transcript)==ix.session(b,ix.pub(a),bytes(32),transcript)` | `True` | Acuerdo |
| `len(ix.session(a,ix.pub(b),bytes(32),transcript))` | `32` | Longitud, no secreto |
| `ix.session(a,ix.pub(b),bytes(32),b'A')!=ix.session(a,ix.pub(b),bytes(32),b'B')` | `True` | Contexto |
| `ix.session(a,bytes(32),bytes(32),transcript)` | `ValueError (esperado)` | Rechaza nulo |
| `ix.context(b'',b'')` | `ValueError (esperado)` | Públicas inválidas |
| `ix.exchange_demo()` | `(True, True)` | Acuerdo y apertura local |

**Total: 59 expresiones evaluadas.** No se contabilizan como tests independientes de la suite.
