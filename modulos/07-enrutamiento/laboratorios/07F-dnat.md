# 07-F — DNAT y publicación bajo política

[Índice](../README.md) · [Teoría](../06-dnat-y-publicacion.md) · [Código](../codigo/dnat_modelo.py)

**Tiempo:** 75 min. Modelo declarativo offline. No ejecutar port forwarding, publicación Docker ni firewall.
```bash
python3 -B codigo/dnat_modelo.py
```
1. Cliente198.51.100.10→192.0.2.5:443 TCP: mapea a 10.7.2.20:8443; permitido_modelo. Cliente203.0.113.10 mismo destino: mapea pero denegado_modelo. 5432 no publicación.
2. Caso UDP443: sin_publicacion. Crea otra publicación ambigua en memoria y verifica rechazo.
3. Escribe retorno conceptual: backend 10.7.2.20:8443→cliente:51000; gateway restituye origen 192.0.2.5:443. No implementado en programa; NAT retorno depende ruta/estado. 
4. Dibuja hairpin: cliente y backend misma subred, cliente apunta a externo, retorno directo no coincide. Compara SNAT hairpin vs split DNS según diseño, preservación de IP y TLS. 
5. Inventario proxy público/API privada/DB privada; identifica bind, publicación, ruta, política y autorización, cada una evidencia distinta. 
```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from dnat_modelo import decidir,REGLAS
from nat_estado import Flujo
assert decidir(Flujo("UDP","198.51.100.10",51000,"192.0.2.5",443),REGLAS)["estado"]=="sin_publicacion"
PY
```
**Evidencia:** matriz permitidos/denegados, regreso y seguridad. No implica ACL real ni servidor ejecutándose.
