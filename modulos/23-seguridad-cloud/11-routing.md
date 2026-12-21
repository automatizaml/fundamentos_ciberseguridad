# Lección 11 — Tablas de rutas, gateway, NAT, private subnets e IPv6

[Índice](README.md) · [Anterior](10-topologia.md) · [Siguiente](12-firewall.md)

Una ruta responde destino -> siguiente salto/interface según prioridades del sistema. Longest prefix match elige prefijo más específico entre rutas aplicables; proveedores tienen reglas de precedencia, propagación y rutas especiales que pueden variar. Una tabla ficticia tiene 0.0.0.0/0 -> nat, 10.42.0.0/16 -> local, 10.42.30.0/24 -> private. Destino 10.42.30.7 coincide con los tres, /24 gana. IPv6 tiene tabla separada: ::/0 no equivale a 0.0.0.0/0. Dos rutas empatadas exigen política explícita; nuestro modelo retorna None si diferentes targets con mismo prefijo, no implementa ECMP ni prioridades de proveedor.

Subnet pública en AWS típicamente tiene ruta a Internet Gateway; interfaz necesita dirección/condiciones y reglas para comunicación directa. Subred privada puede salir por NAT gateway, que no implica permitir iniciación entrante desde Internet. Azure/GCP/OCI tienen opciones de NAT, gateways, routing y endpoints específicas. Una ruta no es autorización: incluso destino reachable necesita reglas en ambas capas y servicio escuchando, identidad/TLS. NAT no equivale a firewall de aplicación ni bloqueo egress semántico.

Ejemplo de diagnóstico: API no conecta a DB. Comprueba red/origen efectivo, ruta más específica, ACL/SG, DNS, listener, TLS, credenciales DB y pool. No cambies rutas a default pública a ciegas. Un VPC peering o VPN puede introducir acceso no previsto y solapamientos; revisa tablas y propagación bidireccional, tránsito permitido y firewall. Para IPv6 comprueba gateway y salida por diseño, reglas equivalentes de protección, DNS AAAA y listener. Catálogo de consultas se limita a recursos de laboratorio ya identificados, no a escaneo.

## Práctica y evidencia

- [Laboratorio 09: rutas](laboratorios/09-rutas.md) · [Código](codigo/rutas.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R619, R622, R623 en el [catálogo de fuentes](../../docs/referencias.md).
