# Anexo B — AES, modos, GHASH y ChaCha20

[Índice](../README.md)

Expresiones ejecutadas con Python 3.12.16, cryptography 50.0.0 cuando corresponde. Desde esta carpeta del módulo, iniciar `PYTHONPATH=codigo python3 -B` (Linux/macOS). Usar solo vectores públicos o datos sintéticos efímeros. Nunca introducir ni imprimir secretos reales. La tabla indica resultados esperados, no garantías universales. Los errores se comprueban individualmente.

Preparación:
```python
import aes_ronda as ar,modos as mo,gcm_campo as gc,chacha_traza as ch
from cryptography.hazmat.primitives.ciphers import Cipher,algorithms,modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
key=bytes(range(16)) # vector público
state=ar.trace()
```

## Campo de AES y S-box

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `ar.gf_mul(0x57,0x83)` | `193` | Multiplicación GF |
| `hex(ar.gf_mul(0x80,2))` | `'0x1b'` | Reducción 0x11b |
| `hex(0x57*0x83%256)` | `'0x85'` | Producto entero distinto |
| `ar.gf_mul(0x53,0xca)` | `1` | Inverso |
| `ar.gf_mul(0xff,0)` | `0` | Cero |
| `ar.gf_mul(0xff,1)` | `255` | Identidad |
| `ar.gf_mul(0x57,3)==ar.gf_mul(0x57,2)^0x57` | `True` | Producto por tres |
| `ar.gf_mul(0x57,0x83)==ar.gf_mul(0x83,0x57)` | `True` | Conmutativa |
| `ar.gf_mul(0x52,0xa3^0xb4)==ar.gf_mul(0x52,0xa3)^ar.gf_mul(0x52,0xb4)` | `True` | Distributiva |
| `hex(ar.sbox(0))` | `'0x63'` | Inversa y afín |
| `hex(ar.sbox(0x53))` | `'0xed'` | Vector |
| `hex(ar.sbox(0xff))` | `'0x16'` | Último valor |
| `len({ar.sbox(x) for x in range(256)})` | `256` | Permutación |
| `ar.sbox(256)` | `ValueError (esperado)` | Fuera de dominio |

## Ronda y expansión

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `state[0].hex()` | `'00102030405060708090a0b0c0d0e0f0'` | AddRoundKey inicial |
| `state[1].hex()` | `'63cab7040953d051cd60e0e7ba70e18c'` | SubBytes |
| `state[2].hex()` | `'6353e08c0960e104cd70b751bacad0e7'` | ShiftRows |
| `state[3].hex()` | `'5f72641557f5bc92f7be3b291db9f91a'` | MixColumns |
| `state[4].hex()` | `'d6aa74fdd2af72fadaa678f1d6ab76fe'` | Clave de ronda |
| `state[5].hex()` | `'89d810e8855ace682d1843d8cb128fe4'` | Fin ronda 1 |
| `state[3][:4].hex()` | `'5f726415'` | Primera columna |
| `ar.mix(bytes(16))==bytes(16)` | `True` | Linealidad |
| `ar.shift(bytes(range(16))).hex()` | `'00050a0f04090e03080d02070c01060b'` | Orden estado |
| `ar.shift(bytes(15))` | `ValueError (esperado)` | Rechazo longitud |
| `ar.first_key(key)[:4].hex()` | `'d6aa74fd'` | w4 |
| `ar.first_key(key)[4:8].hex()` | `'d2af72fa'` | w5 |
| `ar.first_key(key)[8:12].hex()` | `'daa678f1'` | w6 |
| `ar.first_key(key)[12:].hex()` | `'d6ab76fe'` | w7 |
| `ar.first_key(bytes(15))` | `ValueError (esperado)` | Rechazo clave |
| `Cipher(algorithms.AES(key),modes.ECB()).encryptor().update(bytes.fromhex('00112233445566778899aabbccddeeff')).hex()` | `'69c4e0d86a7b0430d8cdb78070b4c55a'` | Vector público de un bloque, no modo de producción |
| `algorithms.AES(key).block_size` | `128` | 128 bits |
| `algorithms.AES(bytes(32)).key_size` | `256` | AES256 |

## Modos y padding

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `mo.demo()['ECB']` | `[True, True, True]` | Igualdad visible |
| `mo.demo()['CBC']` | `[True, False, False]` | Encadenamiento |
| `mo.demo()['CTR']` | `[True, False, False]` | Flujo del vector |
| `len(mo.padding_demo(0))` | `16` | Vacío |
| `mo.padding_demo(1)[-15:].hex()` | `'0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f'` | Relleno |
| `mo.padding_demo(15)[-1]` | `1` | Un byte |
| `len(mo.padding_demo(16))` | `32` | Bloque extra |
| `mo.padding_demo(16)[-16:].hex()` | `'10101010101010101010101010101010'` | 16 bytes 0x10 |
| `len(mo.padding_demo(17))` | `32` | Dos bloques |
| `len(mo.padding_demo(32))` | `48` | Tres bloques |
| `mo.padding_demo(65)` | `ValueError (esperado)` | Límite local |
| `mo.equal_blocks(b'A'*32+b'B'*16)` | `[True, True, False]` | Igualdad sintética |

## GHASH público

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `hex(gc.R)` | `'0xe1000000000000000000000000000000'` | Reducción |
| `gc.mul(0,123)` | `0` | Cero |
| `gc.mul(1<<127,123)` | `123` | Identidad con orden de bits de norma |
| `gc.mul(123,987)==gc.mul(987,123)` | `True` | Conmutativa |
| `gc.mul(2**128,1)` | `ValueError (esperado)` | Dominio |
| `gc.ghash(123,b'',b'')` | `0` | Entradas vacías |
| `gc.vector()[0]` | `'f38cbb1ad69223dcc3457ae5b6b0f885'` | GHASH vector |
| `gc.vector()[1]` | `'ab6e47d42cec13bdf53a67b21257bddf'` | Tag vector |
| `AESGCM(bytes(16)).encrypt(bytes(12),bytes(16),b'').hex()` | `'0388dace60b6a392f328c2b971b2fe78ab6e47d42cec13bdf53a67b21257bddf'` | Vector público conocido, clave/nonce cero solo test |
| `len(AESGCM(bytes(16)).encrypt(bytes(12),bytes(16),b''))` | `32` | C más tag del vector |
| `AESGCM(bytes(16)).decrypt(bytes(12),bytes.fromhex('0388dace60b6a392f328c2b971b2fe78ab6e47d42cec13bdf53a67b21257bddf'),b'')==bytes(16)` | `True` | Comprobar vector |

## ARX y Poly1305

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `hex(ch.rot(0x80000001,1))` | `'0x3'` | Rotación |
| `tuple(hex(x) for x in ch.quarter(0x11111111,0x01020304,0x9b8d6f43,0x01234567))` | `('0xea2a92f4', '0xcb1cf8ce', '0x4581472e', '0x5881c4bb')` | Quarter-round |
| `ch.quarter(0,0,0,0)` | `(0, 0, 0, 0)` | Estado cero |
| `all(x<2**32 for x in ch.quarter(*([2**32-1]*4)))` | `True` | Acarreo |
| `(2**130-5).bit_length()` | `130` | Primo |
| `ch.poly_demo()` | `'a8061dc1305136c6c22b8baf0c0127a9'` | Vector fijo |
| `int.from_bytes(b'\x01\x02','little')` | `513` | LE |
| `(128).to_bytes(8,'big').hex()` | `'0000000000000080'` | GCM bits |
| `(16).to_bytes(8,'little').hex()` | `'1000000000000000'` | Poly bytes |

**Total: 64 expresiones evaluadas.** No se contabilizan como tests independientes de la suite.
