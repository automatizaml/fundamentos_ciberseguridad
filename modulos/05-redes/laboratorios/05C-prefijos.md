# 05-C — Subnetting IPv4 e IPv6

[Índice](../README.md) · [IPv4](../05-ipv4-cidr.md) · [IPv6](../06-ipv6.md) · [Código](../codigo/direccionamiento.py)

**Tiempo:** 75–100 min. **Alcance:** cálculos puros con direcciones documentales. No asignar IP ni utilizar destinos. Python ipaddress estándar.

```bash
python3 codigo/direccionamiento.py
```

Resultados:
| Entrada | Red | Total | Rango final |
|---|---|---:|---|
| 192.0.2.77/26 | 192.0.2.64/26 | 64 | .127 |
| 2001:db8:5:10::25/64 | 2001:db8:5:10::/64 | 2^64 | 2001:db8:5:10:ffff:ffff:ffff:ffff |

En IPv4 el programa también devuelve máscara 255.255.255.192 y 62 hosts convencionales. En IPv6 no informa broadcast. En_prefijo indica pertenencia relativa al prefijo de origen; no lee rutas.

## Cálculo manual

Para 192.0.2.141/27: máscara 255.255.255.224, salto 32, red .128, final .159, hosts convencionales .129–.158 (30). Comprueba:
```python
import sys
sys.path.insert(0,"codigo")
from direccionamiento import describir,en_prefijo,solapamientos
r=describir("192.0.2.141/27")
assert r["red"]=="192.0.2.128/27"
assert r["hosts_convencionales"]==30
assert en_prefijo("192.0.2.141/27","192.0.2.158")
assert not en_prefijo("192.0.2.141/27","192.0.2.160")
print(describir("192.0.2.8/31"))
print(describir("192.0.2.8/32"))
```

Para /31 y /32 se reporta total 2 y 1; hosts convencionales None. /31 punto a punto ofrece dos extremos según estándar, no una LAN tradicional.

## Solapamientos y familias

```python
assert solapamientos(["192.0.2.0/26","192.0.2.64/26"]) == []
assert len(solapamientos(["192.0.2.0/25","192.0.2.64/26"])) == 1
assert len(solapamientos(["2001:db8:5::/48","2001:db8:5:10::/64"])) == 1
try:
    solapamientos(["192.0.2.77/26"])
except ValueError:
    print("Red no normalizada rechazada")
```

strict=True preserva distinción entre interfaz y red. Prueba prefijo /33 IPv4, familia mixta en pertenencia, /64 IPv6 sin enumerar hosts. Define un plan de cuatro VLAN sin cruces; calcula agregación solo si no invade bloques reservados.

**Evidencia:** tabla manual y resultados de código, dos pruebas negativas, explicación de por qué el prefijo no prueba conectividad. No uses ip addr add o netsh de configuración.
