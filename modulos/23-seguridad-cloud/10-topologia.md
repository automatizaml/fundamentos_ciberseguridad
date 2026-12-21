# Lección 10 — VPC/VCN/VNet: redes virtuales, subredes y dominios de confianza

[Índice](README.md) · [Anterior](09-mfa-jit.md) · [Siguiente](11-routing.md)

VPC (AWS/GCP), VCN (OCI) y VNet (Azure) describen redes virtuales con diferencias en ámbito, routing, asociación de regiones/zonas y firewalls. Subred es rango de direcciones asignado a interfaces/recursos; no implica aislamiento automáticamente. Las rutas, firewall y recursos adjuntos/impuestos completan el diseño. Planifica IPv4/IPv6, solapamientos con VPN, red corporativa y otros entornos, crecimiento y DNS. No tratar 10.0.0.0/8 entero como "privado autorizado": CIDR privado no expresa identidad ni permiso.

~~~text
10.42.0.0/16 (aula)
  10.42.10.0/24 edge/proxy
  10.42.20.0/24 aplicación
  10.42.30.0/24 datos
  otros bloques reservados para gestión/recuperación
~~~

Una /24 IPv4 contiene 2^(32-24)=256 direcciones; proveedor puede reservar más que host/network/broadcast convencionales (p.ej AWS reserva cinco en subred IPv4 típica, verificar modalidad); no inferir de Python IPAddress número asignable. Una /64 v6 tiene 2^64 direcciones; no equivale a 2^64 hosts disponibles/permitidos. Evita overlap: 10.42.10.128/25 está dentro de 10.42.10.0/24 y se solapa. Script usa ip_network y subnet_of/overlaps; rechaza familia incompatible. Proveedor puede imponer mínimos, máximos y reservas no modeladas.

Caso VPS común con una IP pública y redes privadas limitadas: separa proxy público (443), API y DB en bridge interna Docker, control host y firewall proveedor, admin vía red aprobada; si no hay red privada entre VPS, no asumir confidencialidad/aislamiento de tránsito, usa canal autenticado y política TLS/overlay autorizada. No publicar DB. Diseña cuentas, subredes y zonas según capacidades efectivas.

## Práctica y evidencia

- [Laboratorio 08: cidr](laboratorios/08-cidr.md) · [Código](codigo/cidr.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R619, R620, R621 en el [catálogo de fuentes](../../docs/referencias.md).
