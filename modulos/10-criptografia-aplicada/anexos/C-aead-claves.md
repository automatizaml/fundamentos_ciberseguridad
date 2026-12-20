# Anexo C — AEAD, nonces, envoltura y presupuestos

[Índice](../README.md)

Expresiones ejecutadas con Python 3.12.16, cryptography 50.0.0 cuando corresponde. Desde esta carpeta del módulo, iniciar `PYTHONPATH=codigo python3 -B` (Linux/macOS). Usar solo vectores públicos o datos sintéticos efímeros. Nunca introducir ni imprimir secretos reales. La tabla indica resultados esperados, no garantías universales. Los errores se comprueban individualmente.

Preparación:
```python
import aead as ae,nonce as no,envelope as en,presupuesto as cap
from cryptography.hazmat.primitives.keywrap import aes_key_wrap,aes_key_unwrap
from dataclasses import replace
k=bytes.fromhex('000102030405060708090a0b0c0d0e0f')
d=bytes.fromhex('00112233445566778899aabbccddeeff')
w=aes_key_wrap(k,d) # vector publico
v=en.Vault()
e=v.seal(b'A',b'D',b'demo')
v.rotate()
r=v.rewrap(e,b'A',b'D')
```

## Perfil AEAD

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `ae.context('AES256GCM',b'A',b'D').hex()` | `'00000013637572736f31302d726567697374726f2d76310000000941455332353647434d00000001410000000144'` | AAD público |
| `ae.context('AES256GCM',b'A',b'D')!=ae.context('AES256GCM',b'B',b'D')` | `True` | Tenant |
| `ae.context('AES256GCM',b'A',b'D')!=ae.context('CHACHA20POLY1305',b'A',b'D')` | `True` | Algoritmo |
| `type(ae.primitive('AES256GCM',bytes(32))).__name__` | `'AESGCM'` | API |
| `type(ae.primitive('CHACHA20POLY1305',bytes(32))).__name__` | `'ChaCha20Poly1305'` | API |
| `ae.primitive('OTHER',bytes(32))` | `ValueError (esperado)` | Rechazo algoritmo |
| `ae.primitive('AES256GCM',bytes(16))` | `ValueError (esperado)` | Perfil exige 256 |
| `len(ae.seal_once('AES256GCM',b'A',b'D',b'demo')[1].ciphertext)` | `20` | C tag |
| `len(ae.seal_once('CHACHA20POLY1305',b'A',b'D',b'')[1].ciphertext)` | `16` | Etiqueta sola |
| `len(ae.seal_once('AES256GCM',b'A',b'D',b'demo')[1].nonce)` | `12` | 12 bytes |
| `ae.seal_once('AES256GCM',b'A',b'D',bytes(65537))` | `ValueError (esperado)` | Límite 64KiB |

## Nonce, contador simbólico y riesgo

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `no.Counter(b'PUBLICO1').issue().hex()` | `'5055424c49434f3100000000'` | Primer valor simbólico |
| `no.Counter(b'PUBLICO1').issue()==no.Counter(b'PUBLICO1').issue()` | `True` | Problema reinicio |
| `no.Counter(b'PUBLICO1').issue()!=no.Counter(b'PUBLICO2').issue()` | `True` | Prefijos |
| `no.Counter(b'bad')` | `ValueError (esperado)` | Inválido |
| `no.Counter(b'PUBLICO1',0)` | `ValueError (esperado)` | Presupuesto |
| `no.Counter(b'PUBLICO1',2**32+1)` | `ValueError (esperado)` | Desbordamiento |
| `no.collision_estimate(0)` | `-0.0` | Sin eventos |
| `no.collision_estimate(1)` | `-0.0` | Una muestra |
| `no.collision_estimate(10**3)` | `6.304576354526326e-24` | Mil |
| `no.collision_estimate(10**6)` | `6.310880930880853e-18` | Millón |
| `no.collision_estimate(10**9)` | `6.3108872354372935e-12` | Mil millones |
| `no.collision_estimate(10**6,32)` | `1.0` | Espacio corto |
| `no.collision_estimate(10000,32)` | `0.011572881057089044` | Identificadores |
| `no.collision_estimate(10000,64)` | `2.710234380666967e-12` | 64 bits |
| `no.collision_estimate(-1)` | `ValueError (esperado)` | Cuenta inválida |

## Wrap y rewrap

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `w.hex()` | `'1fa68b0a8112b447aef34bd8fb5a7b829d3e862371d2cfe5'` | Vector AES-KW RFC 3394 público |
| `len(w)` | `24` | 16 + 8 |
| `aes_key_unwrap(k,w)==d` | `True` | Unwrap vector |
| `len(aes_key_wrap(bytes(32),bytes(32)))` | `40` | DEK 32 a 40, prueba pública |
| `e.version` | `1` | Versión |
| `e.kid` | `'v1'` | KEK histórica |
| `r.kid` | `'v2'` | KEK actual |
| `len(e.wrapped)` | `40` | 40 bytes |
| `len(e.nonce)` | `12` | 12 bytes |
| `len(e.ciphertext)` | `20` | Cuatro más etiqueta |
| `r.nonce==e.nonce` | `True` | No recifrar |
| `r.ciphertext==e.ciphertext` | `True` | Cuerpo idéntico |
| `v.open(r,b'A',b'D')==b'demo'` | `True` | Apertura |
| `v.open(e,b'A',b'D')==b'demo'` | `True` | Histórica autorizada |
| `v.open(replace(r,version=2),b'A',b'D')` | `ValueError (esperado)` | Versión desconocida |
| `v.retire('v1',1)` | `ValueError (esperado)` | Rechazo con pendientes |
| `v.retire('v2',0)` | `ValueError (esperado)` | Rechazo activa |
| `en.aad(b'A',b'D')!=en.aad(b'A',b'E')` | `True` | Objeto |

## Capacidad

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `cap.envelope_size(0,False)` | `28` | Mínimo 28 |
| `cap.envelope_size(1,False)` | `29` | Un byte |
| `cap.envelope_size(100,False)` | `128` | Cuerpo nonce tag |
| `cap.envelope_size(100,False,True)` | `172` | Base64 |
| `cap.envelope_size(100,True)` | `168` | Con wrap |
| `cap.envelope_size(100,True,True)` | `224` | Base64 sobre completo |
| `cap.envelope_size(2**20)-2**20` | `68` | Sobrecarga por objeto |
| `(cap.envelope_size(100)-100)*10000` | `680000` | Coste 10k objetos |
| `cap.seconds_to_budget(1000,10**8)` | `Fraction(100000, 1)` | Segundos presupuesto ficticio |
| `float(cap.seconds_to_budget(1000,10**8)/3600)` | `27.77777777777778` | Horas |
| `cap.seconds_to_budget(0,100)` | `ValueError (esperado)` | Tasa cero |
| `cap.memory_slots(1024,512,65536)` | `8` | Concurrencia teórica |
| `cap.memory_slots(512,256,19456)` | `13` | Perfil alternativo |
| `cap.memory_slots(512,512,65536)` | `0` | Sin memoria libre |
| `cap.kms_calls(1000,3000,100)` | `4200` | Wrap y unwrap |
| `cap.kms_calls(10,0,0)` | `10` | Solo escrituras |

**Total: 60 expresiones evaluadas.** No se contabilizan como tests independientes de la suite.
