# 09-J — Igualdades algebraicas RSA y Diffie–Hellman

[Índice](../README.md) · [Teoría](../10-puente-rsa-dh.md) · [Código](../codigo/puente_clasico.py)

**Tiempo:** 90 min. Constantes públicas y diminutas, no son claves de uso real. No escribir cifrador ni intercambiar datos.
```bash
python3 -B codigo/puente_clasico.py
```
RSA residuo 7 → (13,7). DH → (8,19,2,2). Calcula p·q, φ, ed y reducción módulo 40; explica por qué m=5, no coprimo con 55, también retorna 5 mediante congruencias mod5 y mod11. Comprueba:
```python
from puente_clasico import rsa_identidad, dh_identidad
assert all(rsa_identidad(m)[1]==m for m in range(55))
assert dh_identidad()==(8,19,2,2)
```
Entrada fuera de intervalo 55 → ValueError. Calcula las potencias para p=23,g=5,a=6,b=15 con pow y en papel por cuadrados repetidos. Todos conocen exponentes; igualdad no comprueba autenticación ni secreto. No aumentar parámetros, no utilizar dados de documentos, no usar el ejercicio como esquema RSA/DH. Dibuja un protocolo real a nivel conceptual (identidad, autenticación, KDF, biblioteca) sin desplegar ni inventar mensaje. Evidencia pruebas, cálculo y cinco requisitos ausentes (padding, KDF, identidad, validación, side channels).
