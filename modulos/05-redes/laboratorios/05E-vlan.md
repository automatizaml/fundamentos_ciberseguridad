# 05-E — Reenvío por VLAN en switch simulado

[Índice](../README.md) · [Teoría](../07-vlan-segmentacion.md) · [Código](../codigo/vlan_modelo.py)

**Tiempo:** 75–90 min. **Alcance:** diccionarios y listas en Python, no crea bridges, VLAN, interfaces ni tramas reales.

```bash
python3 codigo/vlan_modelo.py
```

Predice salidas antes de ejecutar:
| Entrada | Destino | Resultado |
|---|---|---|
| p1 sin tag | portal | p2 sin etiqueta |
| p1 sin tag | difusión | p2 sin tag, p4 con tag 10 |
| p3 sin tag | difusión | p4 con tag 20 |
| p4 VID 30 | portal | rechazado |

explicación: PUERTOS especifica modo y VLAN admitidas; TABLA representa destinos simbólicos conocidos por VLAN. Si entra en access, se asigna VLAN; si troncal, se comprueba etiqueta en lista. Se eligen candidatos y excluyen entrada y puertos no miembros; etiqueta de salida solo en troncal.

## Experimentar

```python
import sys
sys.path.insert(0,"codigo")
from vlan_modelo import reenviar
assert reenviar("p4",20,"datos")["salidas"] == [{"puerto":"p3","vid":None}]
assert reenviar("p1",20,"datos")["estado"]=="rechazado"
assert reenviar("p4",None,"portal")["estado"]=="rechazado"
r=reenviar("p1",None,"desconocido")
assert all(x["puerto"]!="p3" for x in r["salidas"])
print(r)
```

La política de rechazo de etiqueta en access y troncal sin tag es específica del modelo. No dice que cualquier configuración real la cumpla. El objetivo es comprobar ausencia de cruces de dominio en salidas. Un router autorizado puede permitir intercomunicación entre VLAN, que aquí no existe.

## Desafío

En copia local, agrega p5 access VLAN 30, pero no permitas 30 en troncal. Predice difusión desde p5 (sin otro puerto elegible) y prueba que p4 no recibe. Luego añade explícitamente en modelo un p6 acceso VLAN 92 (u otra VLAN ficticia) y diseña pruebas de no cruce. No configures switches ni intentes vulnerar VLAN.

**Evidencia:** tabla de casos, dos negativos, explicación de por qué VLAN no cifra ni reemplaza firewall. Suite: `python3 -B -m unittest discover -s tests -v`.
