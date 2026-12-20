# Módulo 05 — Arquitectura de redes y modelo OSI/TCP-IP

[Anterior: módulo 04](../04-programacion/README.md) · [Siguiente: módulo 06](../06-protocolos/README.md) · [Programa](../../docs/programa.md)

**Nivel:** inicial a intermedio. **Dedicación estimada:** 24–32 horas (no pilotada). Requiere módulos 01–04, Python 3.10+ y terminal. Wireshark o TShark opcionales, solo lectura del archivo sintético; captura loopback en VM propia aislada es una ampliación opcional, con herramienta y permisos previamente autorizados. No se requieren privilegios administrativos, red externa ni librerías Python adicionales.

Una infraestructura que aloja servicios web, bases de datos, RAG y aplicaciones de firma necesita controlar qué componentes se comunican y cómo interpretar evidencia de esa comunicación. Esta unidad estudia las capas, Ethernet, ARP, IPv4, IPv6 y VLAN antes de profundizar en transportes y protocolos del módulo 06.

## Resultados medibles

- Relacionar las capas OSI con la arquitectura TCP/IP sin confundir modelos con protocolos reales.
- Explicar encapsulación, dispositivos de conexión, límites de enlace y dominios de broadcast.
- Decodificar cabecera Ethernet II y etiqueta 802.1Q en bytes artificiales.
- Calcular prefijos IPv4/IPv6, máscaras y solapamientos; distinguir pertenencia de prefijo de decisión real de rutas.
- Describir resolución ARP/ND y evaluar una comparación de vecinos sintéticos sin atribuir automáticamente un ataque.
- Diseñar VLAN y comprobar que replicación de tráfico del modelo respeta sus límites.
- Generar y analizar PCAP artificial, validar cabeceras y checksums, interpretar un datagrama local propio.
- Seleccionar comandos de diagnóstico de bajo impacto y documentar qué observación sí o no prueba.

## Lecciones

| Lección | Tema |
|---|---|
| [5.1](01-modelos-y-capas.md) | OSI, pila TCP/IP y comunicación por capas |
| [5.2](02-medios-topologias.md) | Medios, topologías, switches, routers, métricas |
| [5.3](03-ethernet.md) | Ethernet II, MAC, cabeceras y aprendizaje |
| [5.4](04-arp-y-vecinos.md) | ARP, caché de vecinos y resolución del siguiente salto |
| [5.5](05-ipv4-cidr.md) | IPv4, máscaras, CIDR y subnetting |
| [5.6](06-ipv6.md) | IPv6, direcciones, prefijos, ND y coexistencia |
| [5.7](07-vlan-segmentacion.md) | VLAN, access/trunk, segmentación y límites |
| [5.8](08-encapsulacion-pcap.md) | Encapsulación, checksums, MTU y análisis PCAP |
| [5.9](09-diseno-y-diagnostico.md) | Arquitectura SAD, evidencias y diagnóstico |

## Laboratorios

| Laboratorio | Código/apoyo | Evidencia |
|---|---|---|
| [05-A: modelar red y recorrido](laboratorios/05A-topologia.md) | Diagrama y matriz documental | Capas, límites y siguiente salto |
| [05-B: Ethernet en bytes](laboratorios/05B-ethernet.md) | [ethernet.py](codigo/ethernet.py) | MAC, EtherType, tag, casos truncados |
| [05-C: calculadora de prefijos](laboratorios/05C-prefijos.md) | [direccionamiento.py](codigo/direccionamiento.py) | Máscara IPv4, pertenencia, IPv6 y solapamiento |
| [05-D: vecinos y evidencia](laboratorios/05D-vecinos.md) | [vecinos.py](codigo/vecinos.py) | Comparar referencia y observaciones ficticias |
| [05-E: switch VLAN simulado](laboratorios/05E-vlan.md) | [vlan_modelo.py](codigo/vlan_modelo.py) | Unicast, difusión, rechazo de VLAN |
| [05-F: archivo PCAP sintético](laboratorios/05F-pcap.md) | [tramas_pcap.py](codigo/tramas_pcap.py), [lectura_pcap.py](codigo/lectura_pcap.py) | Cuatro tramas, cabeceras y checksums comprobados |
| [05-G: datagrama propio en loopback](laboratorios/05G-loopback.md) | [loopback_udp.py](codigo/loopback_udp.py) | UDP local real, captura opcional autorizada |
| [05-H: diagnóstico integrado](laboratorios/05H-diagnostico.md) | [Suite Python](tests/test_laboratorios.py) y anexos | Matriz de evidencia y pruebas, sin cambiar host |

Los ejemplos usan bloques reservados para documentación (192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24 y 2001:db8::/32). Nunca se usan como destinos reales; solo IPv4 loopback 127.0.0.1 para el datagrama propio. El PCAP se construye como archivo offline: no transmite ni reproduce tramas.

## Catálogos de referencia

302 ejemplos entre consultas, filtros y expresiones Python, distribuidos en los cuatro primeros anexos, y ocho recetas de diagnóstico/diseño en el quinto.

- [A — Linux: interfaces, vecinos, rutas y diagnóstico local](anexos/A-red-linux.md).
- [B — Windows/PowerShell y macOS: diagnóstico local](anexos/B-red-windows-macos.md).
- [C — Wireshark, TShark, tcpdump y filtros sobre PCAP](anexos/C-analisis-paquetes.md).
- [D — Tabla de direcciones, prefijos, comandos Python y cabeceras](anexos/D-tablas-y-python.md).
- [E — Recetas de diagnóstico y diseño de red](anexos/E-recetas.md).

## Evaluación y control de calidad

[Evaluación](evaluacion.md) · [Soluciones y rúbrica](soluciones.md) · [Glosario](glosario.md) · [Registro de pruebas](registro-pruebas.md) · [Fuentes](../../docs/referencias.md).

Los siete programas Python se comprobaron en Linux; 42 pruebas unitarias aprobadas. El archivo PCAP generado se verificó con el lector didáctico propio, no con Wireshark/TShark (no instalados en el entorno). El datagrama loopback sí fue enviado y recibido; no se realizó una captura en vivo. Windows y macOS están documentados, no probados. La práctica no realiza escaneos ni modificaciones de red.
