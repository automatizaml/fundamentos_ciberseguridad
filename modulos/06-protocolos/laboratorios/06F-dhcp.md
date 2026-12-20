# 06-F — DHCP: opciones TLV y concesión

[Índice](../README.md) · [Teoría](../07-dhcp.md) · [Código](../codigo/dhcp_concesion.py)

**Tiempo:** 75–90 min. No hay servidor DHCP ni broadcast, no usar ipconfig /release o renew, dhclient ni modificar interfaces. Analizar bytes artificiales y estado temporal.

```bash
python3 -B codigo/dhcp_concesion.py
```
Valores: opción 53=5 ACK, máscara 255.255.255.192, router 192.0.2.1, DNS 192.0.2.2, lease 3600, T1=1800, T2=3150. 
1. Explica cookie (4 bytes), código/longitud/valor, PAD y END sin longitud, y por qué validar tamaño antes de acceder. 
2. Dibuja DORA y marca cuándo cliente usa broadcast y cómo relay puede cruzar subred. No todos mensajes son broadcast.
3. A partir de t=0, calcula 1h de lease; T1 a 30 min, T2 a 52 min 30 s, expira a 60 min. Verifica límites.
```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from dhcp_concesion import estado
assert estado(1799,3600)=="BOUND"
assert estado(1800,3600)=="RENEWING"
assert estado(3150,3600)=="REBINDING"
assert estado(3600,3600)=="EXPIRADA"
PY
```
4. Otro lease 7200, T1=3600, T2=6300; haz predicciones para 3599/3600/6300/7200. Timers inconsistentes deben rechazarse.
5. Diferencia RA/SLAAC de DHCPv6; identifica puertos y por qué IPv6 gateway se obtiene normalmente por RA. Consulta R68 (RFC9915 actualizó 8415). 
6. Diagnóstico ficticio: una VM no tiene IPv4 válida, vecino no aparece; anota hipótesis (VLAN, enlace, pool/relay, lease expirado) y evidencia de observación no modificadora. No establecer servidor alternativo.
**Evidencia:** opciones, estados, caso negativo y matriz de hipótesis. Parser no procesa BOOTP completo ni opciones extendidas/duplicadas.
