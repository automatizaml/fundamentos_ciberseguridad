# Registro de pruebas del módulo 07

[Índice](README.md) · [Suite](tests/test_enrutamiento.py)

**Fecha:** 20-12-2026. Entorno Linux x86_64, kernel 6.18.64, Python 3.12.16. Sin paquetes Python externos. iproute2 6.15.0 presente, restricción de netlink en sandbox. Todas las entradas de modelos y PCAP son sintéticas.

## Resultados reproducibles

```bash
python3 -B -m unittest discover -s tests -v
```

Resultado observado:

```text
Ran 84 tests in 0.003s

OK
```

El tiempo es de una ejecución; no usar como benchmark.

| Grupo | Pruebas | Alcance |
|---|---:|---|
| Rutas | 14 | LPM IPv4/IPv6, métricas, default, descartes, empates, prefijos inválidos |
| Política | 7 | Orden, selectores, tabla vacía/miss, descarte, errores |
| Grafo | 6 | Costo mínimo, alternativa, conectividad, input inválido |
| Reenvío | 10 | TTL, MTU, DF, estados y límites de recorrido |
| NAT | 12 | Mapeo, retorno, puertos, expiración, validación |
| DNAT | 5 | Coincidencia, traducción, permiso/denegación y ambigüedad |
| MTU | 8 | Presupuesto, offsets, bordes, DF e inputs inválidos |
| ICMP | 9 | Checksum, eco v4/v6, pseudoheader, códigos/error y corrupción |
| PCAP | 8 | Cabecera y registros, longitudes, IP/ICMP checksums, citas y DF |
| Diagnóstico | 5 | Fases, evidencia incompleta, inconsistencia, esquema |
| **Total** | **84/84** | **Aprobadas** |

Se ejecutaron individualmente los diez scripts; se repitió la ejecución de los nueve que no crean archivo y se comprobó determinismo de la salida del generador con comparación de bytes. `resultados/rutas.pcap`: 1882 B, 6 registros Ethernet, PCAP clásico little endian. SHA-256 observado:

```text
d4d39930d688780d710b7b53ad1d3279df42dff2db995cfd6301771ca9b0200d
```

El binario se regenera localmente, no se versiona. Las tramas se validaron a nivel de bytes con Python, no con un disector independiente. Los timestamps no corresponden a tráfico real. Las demás prácticas incluyen una matriz de arquitectura y cálculos, con predicciones explícitas, no evidencia de un VPS desplegado.

## Límites

- `ip -V` mostró iproute2-6.15.0; consulta `ip -4 route get 127.0.0.1` fue denegada: `Cannot open netlink socket: Operation not permitted`. No se verificó tabla real.
- ping, traceroute, TShark y tcpdump no estaban instalados. No se ejecutaron Wireshark, Windows, macOS, Docker, conntrack/nftables, OSPF/BGP, NAT real ni pruebas activas.
- Los catálogos son referencia técnica, se consultaron especificaciones y documentación oficial; no equivalen a una validación exhaustiva de opciones/versiones.
- No se realizaron escaneos, captura viva, cambios de configuración ni conexiones externas de laboratorio. Los scripts no usan sockets. No se ha pilotado la duración.
- El estado técnico de los modelos no es aprobación editorial del módulo por el titular ni auditoría de la red real.

## Reproducción

Usar una copia limpia, desde carpeta del módulo, ejecutar en orden sugerido en README. Guardar versión, fecha, salida, número de pruebas, casos adicionales y hash opcional. Ante ausencia de una herramienta opcional, conservar el resultado reproducible con Python y anotar limitación.
