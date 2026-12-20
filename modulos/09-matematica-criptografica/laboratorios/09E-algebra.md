# 09-E — Grupos, orden y GF(2^8)

[Índice](../README.md) · [Teoría](../05-grupos-y-campos.md) · [Grupos](../codigo/grupos.py) · [Campo](../codigo/gf256.py)

**Tiempo:** 100–120 min. Modelos pequeños sin cifrado.
```bash
python3 -B codigo/grupos.py
python3 -B codigo/gf256.py
```
Mod8 no generadores, mod17 generadores (3,5,6,7,10,11,12,14). Órbita de 4 mod17 (1,4,16,13), orden4. Demuestra por producto que 3 mod8 tiene orden2. Mod15: φ=8. Crea tabla con órdenes de unidades mod15; explica que orden divide cardinalidad pero no todos generan. 
```python
import grupos as g
import gf256 as gf
assert len(g.unidades(15))==8
assert g.orden(3,17)==16
assert gf.mul(0x57,0x83)==0xc1
assert gf.mul(0x80,2)==0x1b
assert (0x80*2)%256==0
assert all(gf.mul(x,gf.inverso(x))==1 for x in range(1,256))
```
Repite a mano reducción de 0x80 desplazado, producto 57×83 por bits, explica f(X). Prueba gf.inverso(0) y g.orden(3,15), ValueError. Añade prueba distributiva en 4 valores. Entrega tabla de órbitas, pasos XOR y matriz de propiedades. No intentar AES a partir de este fragmento.
