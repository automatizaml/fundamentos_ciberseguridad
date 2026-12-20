# Registro de pruebas — módulo 05

**Fecha:** 19-12-2026. Entorno: Debian GNU/Linux 13, Python 3.12.16. No se modificaron interfaces ni rutas. No hubo conexión a destinos externos por los programas. La documentación de las herramientas y protocolos se consultó por separado.

| Artefacto | Resultado |
|---|---|
| direccionamiento.py | 192.0.2.77/26 → .64/26, máscara 255.255.255.192, última .127, 64 total y 62 hosts convencionales; IPv6 /64 2^64 |
| ethernet.py | Cabecera Ethernet II y etiqueta 802.1Q decodificadas |
| vecinos.py | Tres estados: coincide, revisar_cambio, sin_referencia |
| vlan_modelo.py | Reenvío unicast y difusión dentro de VLAN; rechazo de VLAN no permitida |
| tramas_pcap.py | PCAP clásico little-endian, 342 bytes; cuatro registros de 60, 60, 64, 70 bytes |
| lectura_pcap.py | Cuatro registros decodificados; IPv4 y UDP válidos, UDP IPv6 válido |
| loopback_udp.py | Datagramas en loopback 127.0.0.1; payload 17 bytes recibido; puertos del SO variables |
| suite unittest | 42/42 pruebas aprobadas |

Reproducir en la carpeta del módulo:

```bash
python3 -B -m unittest discover -s tests -v
```

Distribución: direccionamiento 9; Ethernet 6; vecinos 5; VLAN 7; PCAP 14; loopback 1. Se incluyen negativos de prefijos, VLAN fuera del modelo, cabeceras incompletas, datos truncados, checksums inválidos y casos límite. El programa generador no sobrescribe el archivo ya existente; el resultado generado no se incluye en Git.

## Límites de verificación

Las consultas de ejemplo con iproute2 sobre loopback se intentaron, pero el entorno denegó acceso al socket netlink (Operation not permitted); no se aumentaron privilegios. No se dispone de TShark, Wireshark, tcpdump ni PowerShell en el entorno de ejecución. Los filtros y comandos de anexos son catálogo documentado con predicciones basadas en las tramas; **no se ejecutaron exhaustivamente**. No se realizó captura en vivo ni se verificó Windows/macOS. El UDP local sí se ejecutó de extremo a extremo. El PCAP no representa tráfico real y no valida configuraciones de switches reales. El lector es limitado a una sola etiqueta, Ethernet, ARP Ethernet/IPv4, IPv4 sin opciones ni fragmentos, IPv6 base y UDP sin jumbogramas ni procesamiento de extensiones; no es herramienta forense ni pretende sustituir Wireshark. Sin pilotaje ni revisión independiente. Dedicación estimada. El módulo está disponible para revisión editorial.
