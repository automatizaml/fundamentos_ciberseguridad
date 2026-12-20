# 8.4 — Netfilter, nftables, iptables, hooks y prioridades

[Índice](README.md) · [Anterior](03-firewall-estado.md) · [Siguiente](05-firewalls-plataformas.md)

**Objetivos:** seguir recorrido conceptual Linux, ubicar NAT y filtro, interpretar cadenas/hooks y diferenciar frontends.

Netfilter aporta puntos de intervención en el procesamiento de red del kernel. nftables permite reglas, conjuntos, mapas y contadores; nft es herramienta administrativa. iptables es otra interfaz histórica, puede usar frontend sobre nftables o backend legacy. No asumir que la existencia del binario demuestre qué reglas son efectivas. Otros gestores (UFW, firewalld, Docker) administran parte de política.

Una tabla nft agrupa objetos. Cadena base se enlaza con tipo, hook, prioridad y política; cadena regular se alcanza mediante salto u otro procesamiento. Familias ip, ip6, inet, arp, bridge, netdev tienen diferentes capacidades. Importan namespace, dispositivo, hook y prioridad, no nombre de tabla.

```mermaid
flowchart TD
 I[Interfaz entrada] --> PR[Prerouting]
 PR --> R{Decisión de ruta}
 R -->|Local| IN[Input]
 IN --> S[Socket local]
 R -->|Tránsito| F[Forward]
 F --> PO[Postrouting]
 S --> O[Output]
 O --> PO
 PO --> E[Interfaz salida]
```

Diagrama simplificado para caminos comunes IPv4/IPv6; bridge, netdev, offload, reencaminamiento local y namespaces pueden alterar observación. DNAT suele aplicarse prerouting (o output local según caso) antes de decisión de ruta; SNAT normalmente postrouting. Cadenas NAT stateful establecen traducción del primer paquete de flujo, el estado traduce posteriores. No son filtros generales. Port 443 antes y dport 8443 después son observaciones distintas.

## Prioridad y veredictos

Cadena base con prioridad numérica menor suele evaluarse antes de otra con prioridad mayor en mismo hook. Accept termina evaluación de la cadena según regla, pero otro hook o cadena base posterior aún puede descartar. Drop es terminal con respecto al procesamiento ulterior. Jump entra en otra cadena con posibilidad de volver; goto altera continuación. Log y counter por sí solos no permiten. Política base se aplica si llega al final sin veredicto correspondiente. Esto excede el modelo first match: no inferir semántica real a partir del ejercicio.

Ejemplo **solo lectura de sintaxis**, incompleto, no cargar:

```nft
table inet ejemplo_sad {
  chain entrada {
    type filter hook input priority filter; policy drop;
    iifname "lo" counter accept
    ct state invalid counter drop
    ct state established,related counter accept
    ip daddr 192.0.2.10 tcp dport 443 counter accept
    ip6 daddr 2001:db8:8::10 tcp dport 443 counter accept
  }
}
```

Falta gestión, ICMP necesario (especialmente ND y PMTUD), egress, demás dependencias y forwarding según contrato. No es un baseline para aplicar, podría interrumpir administración. IPv6 requiere atención propia; filtrar todo ICMPv6 rompe mecanismos esenciales. No cargar, reemplazar ni vaciar ruleset. El módulo no configura un firewall real.

## Consultas e interpretación

nft --version e iptables --version informan versiones/backend reportado. sudo nft -a list ruleset lista objetos y handles; sudo iptables -S solo reglas de tabla filter predeterminada del frontend; sudo iptables -t nat -S muestra NAT. sudo conntrack -C y -S indican cantidad y estadísticas. ss -lnt muestra listeners del namespace actual. Requieren herramienta y permisos; no activan tracing. Datos pueden ser sensibles: no publicar salidas crudas. Las consultas pueden capturar estados distintos si gestor cambia configuración entre ellas. JSON de nft ayuda a inventario, no prueba flujos. Contadores pueden estar ausentes o reiniciados por otra operación.

## Revisión de cambio y recuperación

Presentar diferencia, fundamento, dependencias por familia/namespace, pruebas positiva/negativa, acceso administrativo de recuperación, versión y plan de vuelta atrás. Validación sintáctica no asegura semántica. No mezclar gestor automático con modificación manual sin entender qué sobrescribe qué. La política de proveedor sigue aplicando independientemente de la del host. Antes de cambiar, distinguir regla no instalada, paquete que toma otra ruta y listener ausente.

**Práctica:** [08-K](laboratorios/08K-arquitectura.md); [catálogo A](anexos/A-linux.md). **Fuentes:** R91, R97, R84, R90.
