# 07-G — CGNAT, IPv6 y arquitectura privada SaaS

[Índice](../README.md) · [Teoría CGNAT](../07-cgnat-ipv6.md) · [Teoría SAD](../12-vps-docker-diagnostico.md)

**Tiempo:** 60–90 min. Documental; no consultar router/proveedor externo ni abrir puerto.
1. Dibuja hogar→router→CGN del proveedor→Internet→VPS. Identifica dirección privada y shared100.64/10. Clasifica 100.63.255.255, 100.64.0.1, 100.127.255.255, 100.128.0.0 contra shared (solo pertenencia). 
```python
import ipaddress as ip
shared=ip.ip_network("100.64.0.0/10")
assert ip.ip_address("100.64.1.2") in shared
assert ip.ip_address("100.128.0.0") not in shared
```
2. Si el hogar está detrás de CGN, explica por qué salida HTTPS al VPS funciona pero publicación de un puerto local no basta. DNS dinámico no cambia control de CGN.
3. Diseña matriz de flujos SAD con redes ingreso/app/datos/gestión/backups, familia y política. Entrada TCP443 y UDP443 solo si h3 previsto; backend/DB privadas. Explica por qué IPv6 global no garantiza acceso permitido y requiere política.
4. Distingue NAT64/DNS64 y IPv4/IPv6 dual stack. No diseñar un traductor propio. 
5. Caso VPN solapa 10.7.2.0/24: documenta rutas esperadas por contexto y plan de cambio reversible, sin aplicar.
**Evidencia:** dos diagramas, matriz de flujos y cálculo de prefijos. 
