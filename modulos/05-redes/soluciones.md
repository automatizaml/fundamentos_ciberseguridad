# Soluciones orientativas y rúbrica

Resolver primero [evaluación](evaluacion.md). Los valores de direcciones son ficticios. Se admiten respuestas equivalentes técnicamente justificadas.

## A (15)
- (5) Datos de aplicación → UDP (transporte) → IP (red/Internet) → Ethernet (enlace/acceso); medio físico lleva señal. OSI separa capas 5–7 que TCP/IP suele reunir en aplicación. No es correspondencia rígida.
- (5) Router recibe trama, desencapsula enlace, consulta ruta, reduce TTL, recalcula checksum de cabecera IPv4 si corresponde, construye nueva trama; MAC cambia por salto, IP origen/destino no cambia bajo supuesto sin NAT. Si TTL expira, no reenvía; puede originar ICMP Time Exceeded sujeto a reglas. 
- (5) Checksum detecta ciertos errores accidentales, no autentica. La confidencialidad requiere protección criptográfica; autenticidad requiere un mecanismo autenticado y claves/identidades confiables.

## B (25)

| Red /26 | Primero | Último | Broadcast |
|---|---|---|---|
| 192.0.2.0 | .1 | .62 | .63 |
| 192.0.2.64 | .65 | .126 | .127 |
| 192.0.2.128 | .129 | .190 | .191 |
| 192.0.2.192 | .193 | .254 | .255 |

Todos 255.255.255.192, 64 direcciones, 62 convencionales (8). .77 y .126 están en .64/26; .128 no (4). VLAN, rutas, vecinos, ACL y listeners pueden alterar alcanzabilidad aun con pertenencia matemática.

Solapamiento (5): el segundo bloque está contenido en .0/25. Desde carpeta del módulo:

```bash
PYTHONPATH=codigo python3 -B - <<'PY2'
from direccionamiento import solapamientos
assert solapamientos(["192.0.2.0/25","192.0.2.64/26"])
assert solapamientos(["192.0.2.0/26","192.0.2.64/26"]) == []
PY2
```

Para una prueba negativa de la política (no se permiten solapamientos), el primer caso debe causar rechazo de la asignación o fallo de aserción que exige lista vacía. El cálculo detecta solapamiento, no modifica red.

Diseño (8): una opción es 192.0.2.0/26, .64/26, .128/26, .192/26 con gateway .1, .65, .129, .193; IPv6 2001:db8:5:10::/64, :20::/64, :30::/64, :40::/64, gateway ficticio ::1 de cada bloque. Matriz ejemplo: usuarios→portal de app; app→DB por servicio de aplicación específico; gestión→servicios administrativos previstos; usuarios→DB directo rechazado; retorno de flujos según política. Esto no implementa reglas. /31 son dos extremos de punto a punto, /32 una dirección, IPv6 /64 son 2^64 direcciones sin broadcast. Recompensar cálculo, justificación, dirección de flujos y límites.

## C (20)
- (5) Sin tag: destino 0–5, origen 6–11, EtherType 12–13, carga desde 14; con un 802.1Q: TPID 12–13, TCI 14–15, EtherType interior 16–17, carga desde 18. TCI A00A: PCP 5, DEI 0, VID 10.
- (5) Vecinos: VLAN10/.1 coincide; VLAN20/.1 cambio por revisar; VLAN10/.5 sin referencia. No probar ataque: verificar inventario, failover, reemplazo o data anterior. 
- (7) p1→portal entrega p2 sin tag; difusión p1 p2 sin tag y p4 VID10; difusión p3 p4 VID20; p4 VID30 rechazado. Otro caso negativo: p1 con tag VID20 debe rechazarse según política simplificada del modelo. Ejemplo `self.assertEqual(reenviar("p1",20,"datos")["salidas"],[])`. La prueba no modela todos los switches comerciales.
- (3) VLAN limita dominio de enlace; no autentica usuarios ni cifra; reglas inter-VLAN controlan flujos, aplicación debe comprobar autorización sobre recursos.

## D (25)

PCAP (6): 24 global + 4 × 16 registro + 60 + 60 + 64 + 70 = 342 bytes. No FCS ni preámbulo.

| Nº | Exterior / interior | VID | Protocolo | Origen → destino u objetivo | TTL/HL | Puertos |
|---|---|---|---|---|---|---|
| 1 | 0806 | — | ARP req | .10 → .11 | — | — |
| 2 | 0806 | — | ARP resp | .11 → .10 | — | — |
| 3 | 8100 / 0800 | 10 | IPv4 UDP | 192.0.2.10 → .11 | 64 | 49152→49153 |
| 4 | 86DD | — | IPv6 UDP | 2001:db8:5::10 → ::11 (mismo prefijo) | 64 | 49152→49153 |

(8): confirmar columnas con el lector. (7): IPv4 mide 36 (20+16), IPv6 56 (40+16); UDP 16 (8+8). El padding de trama IPv4 etiquetada es 10 bytes (64−18−36). Pseudoheader incorpora IP origen, destino, protocolo y longitud para verificar asociación IP/UDP; no es campo UDP transmitido aparte. Cambiar el byte de carga en el ejercicio 05-F deja IPv4 checksum válido, UDP inválido; truncar el PCAP provoca ValueError. (4): `arp` 1–2, `vlan.id == 10` 3, `ipv6 && udp` 4, `tcp` ninguno. BPF opera sobre offsets/tipo enlace; filtro de visualización sobre campos disecados.

## E (15)
- (5) Ambos extremos 127.0.0.1, puertos asignados por sistema, 17 bytes SAD-loopback-demo. Prueba solo datagrama propio local, no acceso externo.
- (5) Vecino ausente puede no haber sido necesitado; FAILED requiere revisar enlace/alcance/configuración. DOWN podría ser administrativo, sin portadora u otra condición. Ejemplos: ip -brief link, ip -4 route show, ip neigh show (VM propia). Ruta no garantiza entrega; caché no garantiza identidad; estado aislado no identifica causa.
- (5) Registrar salida suite, versión, pruebas propias reproducibles, código de retorno y cobertura. En esta entrega 42 pruebas exitosas; extensión válida añade al menos un caso con aserción explícita.

### Criterio de evaluación
Otorga puntuación completa por evidencia reproducible, explicación correcta y limitación explícita; aproximadamente la mitad por respuesta parcialmente correcta que no inventa resultados; cero ante ausencia de respuesta o contradicción del mecanismo. Un error conceptual crítico (ej. VLAN equivale a cifrado, checksum equivale a autenticidad, /64 contiene broadcast) debe corregirse antes de seguir. No penalices no instalar Wireshark, PowerShell u otras herramientas opcionales.
