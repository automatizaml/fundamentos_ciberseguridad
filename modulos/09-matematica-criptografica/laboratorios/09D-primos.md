# 09-D — Primalidad y pruebas de propiedades

[Índice](../README.md) · [Teoría](../04-primos.md) · [Código](../codigo/primos.py)

**Tiempo:** 75–90 min. Entradas enteras n<2^32. No generar primos/clave real ni factorizar datos ajenos.
```bash
python3 -B codigo/primos.py
```
Compara división y es_primo. 341, 561 y 2047 son compuestos; 2047 pasa base2, no pasa el conjunto de bases. Comprueba 2^340 mod341=1 y gcd(2,341)=1. Escribe tabla s,d para 21,17,97; n=97 da 96=2^5·3. Para 21,a=2, cuadrados 11,16, falla; para 17,a=3, 3,9,13,16 pasa.
```python
from primos import por_division, es_primo, pasa_base
assert pow(2,340,341)==1
assert pasa_base(2047,2) and not es_primo(2047)
assert all(es_primo(n)==por_division(n) for n in range(1000))
```
La concordancia prueba intervalo recorrido, no teorema general. Justifica bases y límite con R114; pon n=2**32, base n−1 y candidato par en pasa_base, documenta ValueError. Predicción de división de prueba a mano para 91,121,97. Entrega cálculo, tests y limitaciones. No ampliar rangos ni usar generación de claves.
