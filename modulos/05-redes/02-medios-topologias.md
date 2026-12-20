# 5.2 — Medios, dispositivos y métricas

[Índice](README.md) · [Anterior](01-modelos-y-capas.md) · [Siguiente](03-ethernet.md)

**Objetivo:** distinguir topología física/lógica, responsabilidades de switch/router y métricas; formular una hipótesis comprobable ante un fallo.

## Componentes básicos

Las interfaces de red intercambian datos mediante medios que dependen de tecnología: cable de cobre, fibra y radio. La capa física se ocupa de señales y codificación, alcance y parámetros. Una interfaz puede estar virtualizada (bridge, veth, virtual NIC, VPN); su estado lógico no necesariamente describe un cable propio. En una VM, el host o hipervisor participa en el recorrido. En contenedores, namespaces y bridges virtuales pueden presentar topología diferente.

| Elemento | Función común | Límite |
|---|---|---|
| NIC | Interfaz de comunicación | No determina por sí sola autorización |
| Repetidor | Extiende señal según tecnología | No toma decisiones IP |
| Switch/bridge | Reenvío de tramas a nivel de enlace | No es automáticamente firewall |
| Router | Reenvío de paquetes entre redes | Depende de rutas y políticas |
| Firewall | Evalúa tráfico según política y contexto | No corrige errores de autorización de negocio |
| Punto de acceso | Conecta clientes inalámbricos | Seguridad depende de configuración y autenticación |

Un producto puede combinar varias funciones: router doméstico con switch, AP y NAT; switch multicapa con funciones de router. Conviene identificar la función realizada en un salto, no solo el nombre del dispositivo.

```mermaid
flowchart LR
    E1[Estación demo A] --- S[Switch de acceso]
    E2[Portal demo B] --- S
    S --- R[Router / política]
    R --- S2[Switch otra red]
    S2 --- DB[Base de datos demo]
```

Una topología física describe conexiones; una lógica describe dominios, VLAN, interfaces virtuales y caminos de reenvío. Dos equipos conectados físicamente al mismo switch pueden pertenecer a VLAN distintas. El gráfico no autoriza tráfico; una política de firewall define cruces permitidos.

## Dominios de colisión y difusión

En Ethernet antiguo compartido, varios nodos podían disputar el acceso al medio; en enlaces conmutados full-duplex modernos no existe el mismo mecanismo de colisiones en el enlace. Un dominio de broadcast es el alcance de entrega de difusión de enlace. Un switch con una sola VLAN puede replicar una trama de broadcast por otros puertos elegibles. VLAN define dominios lógicos separados; un router no reenvía de modo general tramas Ethernet broadcast a otra red.

No confundir difusión de enlace con alcance IP. IPv6 utiliza multicast para determinadas funciones y no emplea broadcast IP. El tipo de medio y la configuración pueden afectar dónde se observa tráfico.

## Métricas

| Métrica | Unidad | Interpretación |
|---|---|---|
| Capacidad nominal | bit/s | Velocidad de enlace anunciada, no rendimiento de aplicación |
| Throughput | bit/s | Datos transferidos por intervalo |
| Goodput | bit/s | Carga útil de interés entregada, según definición |
| Latencia | ms | Tiempo entre puntos definidos; distinguir ida y RTT |
| Pérdida | % | Fracción de unidades que no llegan bajo medición |
| Jitter | ms | Variación temporal según medición |
| MTU | bytes | Máximo de unidad de red por enlace, según protocolo/interfaz |

Ejemplo ideal: transmitir 1 MiB (1.048.576 bytes) por enlace a 100 Mbit/s tomaría al menos 8.388.608/100.000.000 = 0,083886 s de serialización, ignorando overhead, colas y retransmisiones. Mbps no equivale a MB/s; SI bit/s y unidades binarias difieren. Dos enlaces de alta capacidad pueden tener latencia elevada, y un puerto a 1 Gbit/s no garantiza ese ancho para una VM.

Si la base de datos responde lenta, observa CPU, latencia de operaciones, tamaño de respuesta, contadores de errores y límites de enlace. No concluyas saturación de red por una sola métrica. El cliente puede esperar por aplicación, DNS, autenticación o bloqueo DB.

## Consolidación

Describe qué necesitas medir para distinguir cable/enlace caído de ruta no disponible, y ruta correcta de servicio no escuchando. Usa solo consultas de estado local del [anexo A](anexos/A-red-linux.md) o [anexo B](anexos/B-red-windows-macos.md), sin iniciar pruebas externas ni cambiar interfaces.

**Fuentes:** R44, R45, R51 y R56.
