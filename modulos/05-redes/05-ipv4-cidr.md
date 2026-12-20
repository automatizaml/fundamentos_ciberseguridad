# 5.5 — IPv4, CIDR y cálculo de subredes

[Índice](README.md) · [Anterior](04-arp-y-vecinos.md) · [Siguiente](06-ipv6.md)

**Objetivo:** calcular máscara, red, rango y solapamientos, explicando excepciones /31 y /32.

## Representación y prefijo

Una dirección IPv4 ocupa 32 bits, normalmente cuatro octetos decimal de 0–255. CIDR expresa número de bits iniciales de prefijo. /26 significa 26 bits de red y 6 bits restantes. Una máscara clásica /26 es 255.255.255.192 (último octeto 11000000₂). Al aplicar AND entre dirección y máscara obtienes dirección de red normalizada. En IPv4 convencional, activar todos los bits de host da la dirección final/broadcast de esa subred.

Ejemplo **192.0.2.77/26**:

```text
Último octeto IP      77 = 01001101
Máscara              192 = 11000000
AND                   64 = 01000000
Último octeto final  127 = 01111111
```

La red es 192.0.2.64/26. Tiene 2^6 = 64 direcciones. En red tradicional multiacceso (prefijo <= /30), se excluyen dirección de red y broadcast para contar 62 direcciones de host convencionales: 192.0.2.65–192.0.2.126. No implica 62 hosts activos ni autoriza uso de bloque documental.

| Prefijo | Máscara | Direcciones totales | Hosts convencionales* |
|---:|---|---:|---:|
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /29 | 255.255.255.248 | 8 | 6 |
| /30 | 255.255.255.252 | 4 | 2 |
| /31 | 255.255.255.254 | 2 | excepción punto a punto |
| /32 | 255.255.255.255 | 1 | dirección individual/ruta host |

*El conteo no incluye otras restricciones de red. /31 puede usar ambas direcciones en enlaces punto a punto según RFC 3021; /32 representa una sola dirección y no se interpreta como LAN convencional. El programa devuelve None para hosts_convencionales de esos prefijos para evitar aplicar n−2 erróneamente.

## Dividir y combinar

Dividir /24 en cuatro /26 requiere dos bits adicionales:
| Bloque | Inicio | Final |
|---|---|---|
| 192.0.2.0/26 | .0 | .63 |
| 192.0.2.64/26 | .64 | .127 |
| 192.0.2.128/26 | .128 | .191 |
| 192.0.2.192/26 | .192 | .255 |

Solapamiento: 192.0.2.0/25 cubre .0–.127 y contiene 192.0.2.64/26. No asignes esos prefijos a dos VLAN que deban intercomunicarse normalmente; la decisión de rutas podría ser ambigua desde perspectiva de diseño aunque longest-prefix match sea determinista según tabla. Una agregación correcta exige contigüidad, alineación y política; sumar bloques separados puede incluir espacio no asignado. Longest-prefix match se profundiza en módulo 07.

## Direcciones especiales

RFC 1918 reserva 10/8, 172.16/12 y 192.168/16 para redes privadas (reutilización, no enrutamiento global directo habitual); no significa seguras. 127/8 es loopback IPv4. 169.254/16 corresponde a link-local según reglas específicas; no tratarlo como direccionamiento global. Bloques 192.0.2/24, 198.51.100/24 y 203.0.113/24 están reservados para documentación; se usan únicamente en cálculos y PCAP sintéticos. No asignar esos valores a hosts reales ni enviar tráfico a ellos.

En Python, ip_interface normaliza red de una dirección/prefijo; ip_network con strict=True rechaza bits de host no cero (p. ej., 192.0.2.77/26). La clasificación is_private tiene semántica de biblioteca basada en registros especiales, no equivale exactamente a RFC 1918; no usarla sola para decidir confianza o firewall.

## Pertenencia no equivale a conectividad

192.0.2.100 pertenece al mismo prefijo .64/26 de .77, pero podrían estar en VLAN diferentes, firewall, VRF/namespace o interfaz no disponible. La pertenencia es cálculo, no consulta de tabla real. El sistema puede tener rutas más específicas. Si está fuera, no prueba indisponibilidad: puede existir ruta interred.

**Práctica:** [05-C](laboratorios/05C-prefijos.md): calcula .141/27, /31, /32 y solapamiento en papel; contrasta código sin operaciones de red.

**Fuentes:** R47, R48 y R55.
