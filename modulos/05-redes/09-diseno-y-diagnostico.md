# 5.9 — Diseño de red SAD y diagnóstico por evidencia

[Índice](README.md) · [Anterior](08-encapsulacion-pcap.md)

**Objetivo:** diseñar un diagrama lógico, asignar prefijos no solapados y utilizar pasos de diagnóstico con alcance conocido.

## Caso de arquitectura

SAD necesita portal web, API, base datos, respaldo y administración. En un diseño hipotético de práctica:
- VLAN 10 usuarios: 192.0.2.0/26, 2001:db8:5:10::/64.
- VLAN 20 aplicaciones: 192.0.2.64/26, 2001:db8:5:20::/64.
- VLAN 30 datos: 192.0.2.128/27, 2001:db8:5:30::/64.
- VLAN 40 gestión: 192.0.2.160/27, 2001:db8:5:40::/64.
- Resto reservado para futura ampliación. Son bloques de documentación, no desplegables como están.

Ejemplo de puerta de enlace ficticia de cada IPv4: .1, .65, .129 y .161 respectivamente. Las direcciones de portal/API en .64/26 se asignarían bajo un diseño autorizado real con prefijos propios, evitando superposición con VPN, redes de contenedores y sedes. No copies estas IP de documentación a tu máquina.

```mermaid
flowchart TD
    U["Usuarios V10"] --> F["Router / firewall de política"]
    F --> P["Portal/API V20"]
    P --> F
    F --> D["DB / respaldo V30"]
    A["Admin V40"] --> F
```

El diagrama identifica límites. Las flechas no significan autorización de cualquier protocolo/dirección; cada flujo debe representarse con origen/destino, servicio, sentido y propósito. No se aborda todavía reglas concretas de producción.

## Secuencia de diagnóstico

1. Define síntoma y ámbito. ¿Equipo propio de práctica? ¿Familia IPv4 o IPv6? ¿operación de enlace, IP, transporte o aplicación?
2. Observa estado de interfaz y contadores. No cambies link ni dirección por primera hipótesis.
3. Confirma prefijo y ruta prevista de destino propio. Recuerda namespaces de contenedor/VM.
4. Observa caché de vecinos y estado. Ausencia no equivale a host caído.
5. Identifica listeners locales de servicio autorizado. Un listener no prueba accesibilidad a través de firewall.
6. Examina registro de aplicación o PCAP propio acotado, minimiza datos. Diagnostica solo con cobertura conocida.
7. Verifica hipótesis con una prueba reproducible no destructiva. Si necesitas cambios, diseñar prueba de laboratorio, autorización, respaldo, rollback y criterios de aprobación.

| Síntoma | Evidencia | Conclusión no válida por sí sola |
|---|---|---|
| Interface DOWN | estado reportado | cable roto necesariamente |
| Vecino INCOMPLETE | cache en ese instante | existe ataque ARP |
| Dos prefijos solapados | cálculo | se perdió toda conectividad |
| Listener local | dirección/puerto | Internet puede acceder |
| Checksum inválido | campo en archivo capturado | paquete malicioso |
| Datagrama local recibido | payload y endpoint propio | red externa correcta |

No publiques direcciones, MAC, configuración o PCAP reales de la organización en repositorios públicos. Los ejemplos de comando de anexos son para consultas de bajo impacto en equipo/VM de laboratorio propios. No se usan Nmap ni escaneo, ARP activo ni herramientas de cambio de red.

**Práctica:** [05-H](laboratorios/05H-diagnostico.md) y [anexo E](anexos/E-recetas.md). Diseña seis pruebas positivas y negativas de topología/modelo y conserva los resultados. 

**Fuentes:** R44–R56.
