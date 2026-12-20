# Anexo D — ML-KEM, ML-DSA, SLH-DSA, álgebra y capacidad

Desde la carpeta del módulo, abre PYTHONPATH=codigo python3 -B. Pega la preparación y ejecuta expresiones (o guárdalas en un script propio con el mismo PYTHONPATH). Cada fila fue evaluada en Linux de referencia. Solo fixtures y vectores públicos; no imprimir privadas ni datos de terceros. Salidas de hashes/curvas/longitudes son evidencia observada, no certificación.

```python
import pq_firma as pq,pq_kem as kem,hibrido as hy,reticulo as rt,migracion as mi
```

| Expresión Python | Resultado comprobado | Interpretación |
|---|---|---|
| `pq.demo('ML-DSA-44')` | `(2420, True, False, False, False)` | Firma, longitud y tres negativas de laboratorio |
| `pq.demo('ML-DSA-65')` | `(3309, True, False, False, False)` | Firma, longitud y tres negativas de laboratorio |
| `pq.demo('ML-DSA-87')` | `(4627, True, False, False, False)` | Firma, longitud y tres negativas de laboratorio |
| `pq.demo('SLH-DSA-SHA2-128s')` | `(7856, True, False, False, False)` | Firma, longitud y tres negativas de laboratorio |
| `pq.demo('SLH-DSA-SHA2-128f')` | `(17088, True, False, False, False)` | Firma, longitud y tres negativas de laboratorio |
| `pq.demo('SLH-DSA-SHAKE-128s')` | `(7856, True, False, False, False)` | Firma, longitud y tres negativas de laboratorio |
| `kem.demo('ML-KEM-512')` | `(768, 32, True, True, True)` | ct, secreto, igualdad, rechazo implícito, longitud |
| `kem.demo('ML-KEM-768')` | `(1088, 32, True, True, True)` | ct, secreto, igualdad, rechazo implícito, longitud |
| `kem.demo('ML-KEM-1024')` | `(1568, 32, True, True, True)` | ct, secreto, igualdad, rechazo implícito, longitud |
| `hy.demo('valid')` | `(True, True, True)` | Política AND dual |
| `hy.demo('classical')` | `(False, True, False)` | Política AND dual |
| `hy.demo('pq')` | `(True, False, False)` | Política AND dual |
| `hy.demo('wrong-context')` | `(False, False, False)` | Política AND dual |
| `hy.demo('missing')` | `(True, False, False)` | Política AND dual |
| `hy.demo('wrong-pub')` | `(True, False, False)` | Política AND dual |
| `rt.mul((0,0,0,1),(0,1,0,0))` | `(16, 0, 0, 0)` | x^4 = -1 en juguete |
| `rt.mul((1,2,0,0),(3,4,0,0))` | `(3, 10, 8, 0)` | Convolución de dos polinomios |
| `rt.norm((-1,17,18,0))` | `(16, 0, 1, 0)` | Coeficientes módulo 17 |
| `rt.add((16,16,16,16),(1,1,2,3))` | `(0, 0, 1, 2)` | Suma módulo 17 |
| `rt.error(4)` | `104` | Error circular por coeficiente |
| `rt.error(10)` | `2` | Error circular por coeficiente |
| `rt.error(11)` | `1` | Error circular por coeficiente |
| `rt.compress(3329,4)` | `ValueError (rechazo)` | Fuera de campo |
| `rt.decompress(16,4)` | `ValueError (rechazo)` | Fuera del dominio comprimido |
| `mi.demo()` | `((1, 5), 2415570000, 46720000)` | Brecha de escenarios y tamaño |
| `rt.compress(0,1)` | `0` | Compresión de coeficiente pública |
| `rt.compress(1,1)` | `0` | Compresión de coeficiente pública |
| `rt.compress(1664,1)` | `1` | Compresión de coeficiente pública |
| `rt.compress(1665,1)` | `1` | Compresión de coeficiente pública |
| `rt.compress(3328,1)` | `0` | Compresión de coeficiente pública |
| `rt.compress(0,4)` | `0` | Compresión de coeficiente pública |
| `rt.decompress(rt.compress(0,4),4)` | `0` | Roundtrip con error circular |
| `rt.compress(1,4)` | `0` | Compresión de coeficiente pública |
| `rt.decompress(rt.compress(1,4),4)` | `0` | Roundtrip con error circular |
| `rt.compress(1664,4)` | `8` | Compresión de coeficiente pública |
| `rt.decompress(rt.compress(1664,4),4)` | `1665` | Roundtrip con error circular |
| `rt.compress(1665,4)` | `8` | Compresión de coeficiente pública |
| `rt.decompress(rt.compress(1665,4),4)` | `1665` | Roundtrip con error circular |
| `rt.compress(3328,4)` | `0` | Compresión de coeficiente pública |
| `rt.decompress(rt.compress(3328,4),4)` | `0` | Roundtrip con error circular |
| `rt.compress(0,5)` | `0` | Compresión de coeficiente pública |
| `rt.compress(1,5)` | `0` | Compresión de coeficiente pública |
| `rt.compress(1664,5)` | `16` | Compresión de coeficiente pública |
| `rt.compress(1665,5)` | `16` | Compresión de coeficiente pública |
| `rt.compress(3328,5)` | `0` | Compresión de coeficiente pública |
| `rt.compress(0,8)` | `0` | Compresión de coeficiente pública |
| `rt.compress(1,8)` | `0` | Compresión de coeficiente pública |
| `rt.compress(1664,8)` | `128` | Compresión de coeficiente pública |
| `rt.compress(1665,8)` | `128` | Compresión de coeficiente pública |
| `rt.compress(3328,8)` | `0` | Compresión de coeficiente pública |
| `rt.compress(0,10)` | `0` | Compresión de coeficiente pública |
| `rt.decompress(rt.compress(0,10),10)` | `0` | Roundtrip con error circular |
| `rt.compress(1,10)` | `0` | Compresión de coeficiente pública |
| `rt.decompress(rt.compress(1,10),10)` | `0` | Roundtrip con error circular |
| `rt.compress(1664,10)` | `512` | Compresión de coeficiente pública |
| `rt.decompress(rt.compress(1664,10),10)` | `1665` | Roundtrip con error circular |
| `rt.compress(1665,10)` | `512` | Compresión de coeficiente pública |
| `rt.decompress(rt.compress(1665,10),10)` | `1665` | Roundtrip con error circular |
| `rt.compress(3328,10)` | `0` | Compresión de coeficiente pública |
| `rt.decompress(rt.compress(3328,10),10)` | `0` | Roundtrip con error circular |
| `rt.compress(0,11)` | `0` | Compresión de coeficiente pública |
| `rt.decompress(rt.compress(0,11),11)` | `0` | Roundtrip con error circular |
| `rt.compress(1,11)` | `1` | Compresión de coeficiente pública |
| `rt.decompress(rt.compress(1,11),11)` | `2` | Roundtrip con error circular |
| `rt.compress(1664,11)` | `1024` | Compresión de coeficiente pública |
| `rt.decompress(rt.compress(1664,11),11)` | `1665` | Roundtrip con error circular |
| `rt.compress(1665,11)` | `1024` | Compresión de coeficiente pública |
| `rt.decompress(rt.compress(1665,11),11)` | `1665` | Roundtrip con error circular |
| `rt.compress(3328,11)` | `2047` | Compresión de coeficiente pública |
| `rt.decompress(rt.compress(3328,11),11)` | `3327` | Roundtrip con error circular |
| `rt.compress(0,12)` | `0` | Compresión de coeficiente pública |
| `rt.compress(1,12)` | `1` | Compresión de coeficiente pública |
| `rt.compress(1664,12)` | `2047` | Compresión de coeficiente pública |
| `rt.compress(1665,12)` | `2049` | Compresión de coeficiente pública |
| `rt.compress(3328,12)` | `4095` | Compresión de coeficiente pública |
| `rt.error(1)` | `832` | Error máximo exhaustivo (no fallo KEM) |
| `rt.error(2)` | `416` | Error máximo exhaustivo (no fallo KEM) |
| `rt.error(3)` | `208` | Error máximo exhaustivo (no fallo KEM) |
| `rt.error(4)` | `104` | Error máximo exhaustivo (no fallo KEM) |
| `rt.error(5)` | `52` | Error máximo exhaustivo (no fallo KEM) |
| `rt.error(10)` | `2` | Error máximo exhaustivo (no fallo KEM) |
| `rt.error(11)` | `1` | Error máximo exhaustivo (no fallo KEM) |
| `rt.error(12)` | `0` | Error máximo exhaustivo (no fallo KEM) |
| `mi.sig_budget('Ed25519',1000,2)` | `128000` | Bytes crudos para dos firmas por documento |
| `mi.sig_budget('Ed25519',365000,2)` | `46720000` | Bytes crudos para dos firmas por documento |
| `mi.base64_size(mi.SIZES['Ed25519'])` | `88` | Longitud base64 con padding por firma |
| `mi.sig_budget('RSA-2048',1000,2)` | `512000` | Bytes crudos para dos firmas por documento |
| `mi.sig_budget('RSA-2048',365000,2)` | `186880000` | Bytes crudos para dos firmas por documento |
| `mi.base64_size(mi.SIZES['RSA-2048'])` | `344` | Longitud base64 con padding por firma |
| `mi.sig_budget('ML-DSA-44',1000,2)` | `4840000` | Bytes crudos para dos firmas por documento |
| `mi.sig_budget('ML-DSA-44',365000,2)` | `1766600000` | Bytes crudos para dos firmas por documento |
| `mi.base64_size(mi.SIZES['ML-DSA-44'])` | `3228` | Longitud base64 con padding por firma |
| `mi.sig_budget('ML-DSA-65',1000,2)` | `6618000` | Bytes crudos para dos firmas por documento |
| `mi.sig_budget('ML-DSA-65',365000,2)` | `2415570000` | Bytes crudos para dos firmas por documento |
| `mi.base64_size(mi.SIZES['ML-DSA-65'])` | `4412` | Longitud base64 con padding por firma |
| `mi.sig_budget('ML-DSA-87',1000,2)` | `9254000` | Bytes crudos para dos firmas por documento |
| `mi.sig_budget('ML-DSA-87',365000,2)` | `3377710000` | Bytes crudos para dos firmas por documento |
| `mi.base64_size(mi.SIZES['ML-DSA-87'])` | `6172` | Longitud base64 con padding por firma |
| `mi.sig_budget('SLH-DSA-SHA2-128s',1000,2)` | `15712000` | Bytes crudos para dos firmas por documento |
| `mi.sig_budget('SLH-DSA-SHA2-128s',365000,2)` | `5734880000` | Bytes crudos para dos firmas por documento |
| `mi.base64_size(mi.SIZES['SLH-DSA-SHA2-128s'])` | `10476` | Longitud base64 con padding por firma |
| `mi.sig_budget('SLH-DSA-SHA2-128f',1000,2)` | `34176000` | Bytes crudos para dos firmas por documento |
| `mi.sig_budget('SLH-DSA-SHA2-128f',365000,2)` | `12474240000` | Bytes crudos para dos firmas por documento |
| `mi.base64_size(mi.SIZES['SLH-DSA-SHA2-128f'])` | `22784` | Longitud base64 con padding por firma |
| `mi.priority(mi.Asset("archivo",8,3,12),3)` | `(8, 12)` | Brecha confidencialidad/evidencia según hipótesis |
| `mi.priority(mi.Asset("archivo",8,3,12),5)` | `(6, 10)` | Brecha confidencialidad/evidencia según hipótesis |
| `mi.priority(mi.Asset("archivo",8,3,12),8)` | `(3, 7)` | Brecha confidencialidad/evidencia según hipótesis |
| `mi.priority(mi.Asset("archivo",8,3,12),10)` | `(1, 5)` | Brecha confidencialidad/evidencia según hipótesis |
| `mi.priority(mi.Asset("archivo",8,3,12),12)` | `(0, 3)` | Brecha confidencialidad/evidencia según hipótesis |
| `mi.priority(mi.Asset("archivo",8,3,12),15)` | `(0, 0)` | Brecha confidencialidad/evidencia según hipótesis |
| `mi.priority(mi.Asset("archivo",8,3,12),20)` | `(0, 0)` | Brecha confidencialidad/evidencia según hipótesis |
| `mi.sig_budget("ML-DSA-44",365000,2)+mi.sig_budget("Ed25519",365000,2)` | `1813320000` | Coste dual crudo |
| `mi.sig_budget("ML-DSA-44",365000,2)*3` | `5299800000` | Tres copias crudas |
| `mi.sig_budget("none",1)` | `ValueError (rechazo)` | Algoritmo fuera de perfil |
| `mi.sig_budget("Ed25519",-1)` | `ValueError (rechazo)` | Volumen inválido |

**Total: 115 expresiones evaluadas.** Los rechazos forman parte de la evidencia. No alteres validaciones para evitar excepciones.
