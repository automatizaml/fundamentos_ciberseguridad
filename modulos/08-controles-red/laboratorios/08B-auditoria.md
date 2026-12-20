# 08-B — Reglas ocultas y conflicto

[Índice](../README.md) · [Teoría](../02-firewall-reglas.md) · [Código](../codigo/auditar_reglas.py)

**Tiempo:** 45–75 min. Python offline.
```bash
python3 -B codigo/auditar_reglas.py
```
La regla deny-db cubre allow-app. El hallazgo imprime conflicto. Dibuja redes /16, /24 y /32, justifica inclusión con ipaddress, puerto y cadena. Reordena reglas en una copia de lista, audita y evalúa un paquete con decidir() para demostrar que el comportamiento cambia. Cambia acciones iguales y observa redundante. Define un rango que se solape sin cubrir completamente al posterior (4999–5001 frente a 5000–6000); no debe declararse ocultamiento total. Define una regla IPv6 o cadena distinta: tampoco.

Ejercicio avanzado: construye dos reglas que cubran en conjunto un bloque dividido (/25 y /25) y una posterior /24; indica por qué el algoritmo no detecta unión. No presentar beneficio o ausencia de hallazgos como prueba de equivalencia. Entrega tabla y test negativo propio. Restauración: usar fuentes originales en copia; no hay configuraciones.
