# Anexo C — Registros TLS, handshake, HKDF, mTLS

Ejecuta desde la carpeta del módulo: PYTHONPATH=codigo python3 -B. Primero pega la preparación; luego ejecuta las expresiones individualmente. Todas fueron evaluadas en el entorno de referencia. Los booleanos y excepciones son observaciones, no prueba de seguridad universal. Datos propios de aula; no imprime privadas.

```python
import ssl
import tls_bio as tb, tls_records as tr, clienthello as he
import tls_schedule as ks, mtls, sni_alpn as sa
h=he.preview()
cwire,swire,awire,ok=tr.demo()
```

| Expresión Python | Salida observada | Interpretación |
|---|---|---|
| `h['legacy_version']` | `'0303'` | ClientHello: legacy_version |
| `h['versions']` | `('0304',)` | ClientHello: versions |
| `h['sni']` | `('portal.test',)` | ClientHello: sni |
| `h['alpn']` | `('h2', 'http/1.1')` | ClientHello: alpn |
| `h['suites']` | `('1302', '1303', '1301')` | ClientHello: suites |
| `h['groups']` | `('11ec', '001d', '0017', '001e', '0018', '0019', '0100', '0101')` | ClientHello: groups |
| `h['signature_algorithms']` | `('0905', '0906', '0904', '0403', '0503', '0603', '0807', '0808', '081a', '081b', '081c', '0809', '080a', '080b', '0804', '0805', '0806', '0401', '0501', '0601')` | ClientHello: signature_algorithms |
| `h["legacy_version"]=="0303"` | `True` | Versión legacy no negociada |
| `"0304" in h["versions"]` | `True` | Supported versions 1.3 |
| `"1301" in h["suites"]` | `True` | Suite AES128 GCM |
| `he.pairs(bytes.fromhex("13011302"))` | `('1301', '1302')` | Vector uint16 |
| `he.pairs(bytes.fromhex("1301ff"))` | `ValueError (rechazo)` | Vector impar |
| `tr.records(bytes.fromhex("160303000101"))[0].content_type` | `22` | Tipo handshake |
| `tr.records(bytes.fromhex("17030300020000"))[0].length` | `2` | Longitud exterior |
| `tr.records(bytes.fromhex("1703030000"))[0].legacy_version` | `'0303'` | Versión legacy |
| `tr.records(bytes.fromhex("160303000201"))` | `ValueError (rechazo)` | Truncado |
| `tr.records(bytes.fromhex("ff03030000"))` | `ValueError (rechazo)` | Tipo fuera de modelo |
| `tr.records(b"")` | `[]` | Flujo vacío |
| `cwire[0].content_type` | `22` | Primer registro cliente |
| `swire[0].content_type` | `22` | Primer registro servidor |
| `all(r.content_type==23 for r in awire)` | `True` | Datos protegidos |
| `ok` | `True` | Ida y vuelta propia |
| `tb.demo()[0]` | `'TLSv1.3'` | Versión TLS efectiva |
| `tb.demo()[1]` | `'TLS_AES_256_GCM_SHA384'` | Suite efectiva |
| `tb.demo()[2]` | `'h2'` | ALPN efectivo |
| `tb.demo()[3]` | `True` | Echo propio verificado |
| `tb.demo(ssl.TLSVersion.TLSv1_2)[0]` | `'TLSv1.2'` | Comparación local 1.2 |
| `tb.demo(ssl.TLSVersion.TLSv1_2)[1]` | `'ECDHE-ECDSA-AES256-GCM-SHA384'` | Suite 1.2 |
| `sa.run()` | `('portal.test', 'http/1.1', 'http/1.1')` | SNI y ALPN HTTP/1.1 |
| `sa.run(("http/1.1","h2"))` | `('portal.test', 'h2', 'h2')` | Preferencia servidor local |
| `sa.run(("curso-test",))` | `('portal.test', None, None)` | Sin ALPN común |
| `mtls.run("A","read")` | `True` | Autenticación y autorización |
| `mtls.run("A","status")` | `True` | Operación autorizada |
| `mtls.run("B","read")` | `False` | Tenant rechazado |
| `mtls.run("A","delete")` | `False` | Operación rechazada |
| `mtls.run(client_identity="spiffe://curso.test/tenant/B/service/api")` | `False` | URI no autorizada |
| `ks.label(b"finished",b"",32).hex()` | `'00200e746c7331332066696e697368656400'` | HkdfLabel pública |
| `ks.label(b"key",b"",16).hex()` | `'001009746c733133206b657900'` | Etiqueta key |
| `ks.label(b"iv",b"",12).hex()` | `'000c08746c73313320697600'` | Etiqueta iv |
| `ks.label(b"",b"",32)` | `ValueError (rechazo)` | Etiqueta vacía rechazada |
| `ks.label(b"key",bytes(256),16)` | `ValueError (rechazo)` | Contexto excede un octeto |
| `ks.nonce(bytes(12),-1)` | `ValueError (rechazo)` | Contador negativo |
| `ks.nonce(bytes(12),2**64)` | `ValueError (rechazo)` | Contador excedido |
| `ks.nonce(bytes(11),1)` | `ValueError (rechazo)` | IV inválido |
| `len(ks.expand(bytes(32),b"aula",33))` | `33` | Expand cruza bloque HMAC |
| `ks.expand(bytes(31),b"aula",32)` | `ValueError (rechazo)` | PRK no SHA256 |
| `ks.trace()["c_hs"]!=ks.trace()["s_hs"]` | `True` | Separación por dirección |
| `ks.trace()['early']` | `'33ad0a1c607ec03b09e6cd9893680ce210adf300aa1f2660e1b22e10f170f92a'` | Vector público RFC8448 |
| `ks.trace()['derived']` | `'6f2615a108c702c5678f54fc9dbab69716c076189c48250cebeac3576c3611ba'` | Vector público RFC8448 |
| `ks.trace()['handshake']` | `'1dc826e93606aa6fdc0aadc12f741b01046aa6b99f691ed221a9f0ca043fbeac'` | Vector público RFC8448 |
| `ks.trace()['c_hs']` | `'b3eddb126e067f35a780b3abf45e2d8f3b1a950738f52e9600746a0e27a55a21'` | Vector público RFC8448 |
| `ks.trace()['s_hs']` | `'b67b7d690cc16c4e75e54213cb2d37b4e9c912bcded9105d42befd59d391ad38'` | Vector público RFC8448 |
| `ks.trace()['master']` | `'18df06843d13a08bf2a449844c5f8a478001bc4d4c627984d5a41da8d0402919'` | Vector público RFC8448 |
| `ks.trace()['server_finished_key']` | `'008d3b66f816ea559f96b537e885c31fc068bf492c652f01f288a1d8cdc19fc8'` | Vector público RFC8448 |
| `ks.nonce(bytes.fromhex("00000000000000000000aabb"),0).hex()` | `'00000000000000000000aabb'` | Nonce XOR contador público |
| `ks.nonce(bytes.fromhex("00000000000000000000aabb"),1).hex()` | `'00000000000000000000aaba'` | Nonce XOR contador público |
| `ks.nonce(bytes.fromhex("00000000000000000000aabb"),2).hex()` | `'00000000000000000000aab9'` | Nonce XOR contador público |
| `ks.nonce(bytes.fromhex("00000000000000000000aabb"),127).hex()` | `'00000000000000000000aac4'` | Nonce XOR contador público |
| `ks.nonce(bytes.fromhex("00000000000000000000aabb"),255).hex()` | `'00000000000000000000aa44'` | Nonce XOR contador público |
| `ks.nonce(bytes.fromhex("00000000000000000000aabb"),256).hex()` | `'00000000000000000000abbb'` | Nonce XOR contador público |
| `ks.nonce(bytes.fromhex("00000000000000000000aabb"),65535).hex()` | `'000000000000000000005544'` | Nonce XOR contador público |
| `ks.nonce(bytes.fromhex("00000000000000000000aabb"),65536).hex()` | `'00000000000000000001aabb'` | Nonce XOR contador público |
| `ks.nonce(bytes.fromhex("00000000000000000000aabb"),4294967296).hex()` | `'00000000000000010000aabb'` | Nonce XOR contador público |
| `ks.nonce(bytes.fromhex("00000000000000000000aabb"),18446744073709551615).hex()` | `'00000000ffffffffffff5544'` | Nonce XOR contador público |
| `len(ks.expand(bytes(32),b"aula",1))` | `1` | Longitud de expansión SHA256 |
| `len(ks.expand(bytes(32),b"aula",16))` | `16` | Longitud de expansión SHA256 |
| `len(ks.expand(bytes(32),b"aula",32))` | `32` | Longitud de expansión SHA256 |
| `len(ks.expand(bytes(32),b"aula",33))` | `33` | Longitud de expansión SHA256 |
| `len(ks.expand(bytes(32),b"aula",48))` | `48` | Longitud de expansión SHA256 |
| `len(ks.expand(bytes(32),b"aula",64))` | `64` | Longitud de expansión SHA256 |
| `len(ks.expand(bytes(32),b"aula",65))` | `65` | Longitud de expansión SHA256 |
| `len(ks.expand(bytes(32),b"aula",8160))` | `8160` | Longitud de expansión SHA256 |

**Total: 72 expresiones evaluadas.** Las excepciones esperadas se documentan como rechazo; no modifiques verificadores para evitarlas.
