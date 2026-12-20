# 05-A — Modelar topología y recorrido por capas

[Índice](../README.md) · [Teoría 5.1](../01-modelos-y-capas.md) · [Teoría 5.2](../02-medios-topologias.md)

**Tiempo:** 45–60 min. **Alcance:** ejercicio documental ficticio, no crear VM ni enviar tráfico. No configura interfaces.

## Escenario

```mermaid
flowchart LR
    A["Cliente demo .10 VLAN 10"] --- S["Switch"]
    B["Portal demo .11 VLAN 10"] --- S
    S --- R["Gateway demo .1"]
    R --- D["Datos demo .70 otra red"]
```

Cliente 192.0.2.10/26 y portal 192.0.2.11/26 están en .0/26; datos 192.0.2.70/26 está en .64/26. Direcciones de documentación, no configurarlas. Suponemos switch y gateway pertinentes, ruta disponible, sin NAT y política de acceso adecuada únicamente para razonar.

## Actividad 1. Recorrido hacia portal

Completa una tabla de capas para un datagrama de la aplicación: texto, longitud, puertos, IP, MAC y medio. ¿Qué MAC debe resolverse cuando es destino directamente conectado? Predicción: la MAC del portal, dentro del mismo dominio de enlace. El switch entrega según tabla y política.

## Actividad 2. Recorrido interred

Si el destino IP fuese .70, el origen identifica siguiente salto según tabla; en el supuesto de gateway .1, la trama se dirige a MAC del gateway, conservando IP de destino .70. Router procesa IP, decrementa TTL, resuelve enlace de salida y construye otra trama. Cambian MAC; IP origen/destino se conservan en supuesto sin NAT. Explica por qué la MAC de la base de datos no se busca mediante broadcast ARP en la VLAN del cliente.

## Actividad 3. Matriz de controles

| Pregunta | Capa/función | Evidencia hipotética |
|---|---|---|
| ¿Link disponible? | Física/enlace | Estado interfaz |
| ¿Mismo prefijo? | IP | Cálculo CIDR |
| ¿Vecino resuelto? | Enlace/IP | Caché de vecino |
| ¿Se permite flujo? | Red/política | Regla y prueba autorizada |
| ¿Usuario autorizado sobre registro? | Aplicación/DB | Prueba por recurso |

Dibuja dos recorridos y añade dos límites de confianza. Señala qué controles faltan en el diagrama. No confundas modelo OSI con una implementación obligatoria ni una función de switch con autorización de negocio.

**Evidencia:** diagrama anotado y respuestas. Si tienes duda de prefijo, consulta [05-C](05C-prefijos.md), sin conectar al destino de documentación.
