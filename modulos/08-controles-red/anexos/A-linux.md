# A — Netfilter y firewalls Linux

[Índice](../README.md) · [Referencias](../../../docs/referencias.md)

Consultas de solo lectura en host propio/autorizado; no ejecutar en producción sin aprobación. Herramientas dependen de distribución, versión y permisos; sudo solo si ya se dispone de autorización. No compartir IP reales, nombres de interfaz/servicio, reglas o salidas. Ejemplos con nombres ficticios: si no existe objeto, documenta y no lo crees. No se verificaron comandos de firewall en esta unidad. Fuentes R91, R97, R98; manual local manda.

## Inventario y contextos

Sin privilegios salvo donde se indica; rutas en anexo 07-A.

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `uname -r` | Kernel ejecutado. |
| `cat /etc/os-release` | Distribución/versión. |
| `nft --version` | Versión herramienta, no confirma reglas instaladas. |
| `iptables --version` | Versión y backend reportado. |
| `ip6tables --version` | Backend IPv6 reportado. |
| `command -v nft` | Presencia del binario. |
| `command -v iptables` | Presencia frontend. |
| `command -v iptables-nft` | Frontend compatible, no confirma uso. |
| `command -v iptables-legacy` | Backend legacy disponible. |
| `command -v conntrack` | Presencia herramienta. |
| `command -v ufw` | Presencia gestor UFW. |
| `command -v firewall-cmd` | Presencia firewalld. |
| `ip -br link show` | Interfaces, estado administrativo. |
| `ip -br addr show` | Direcciones ligadas por contexto. |
| `ip -d link show` | Detalles / tipo de enlace. |
| `ip -4 route show table all` | Rutas IPv4, contexto actual. |
| `ip -6 route show table all` | Rutas IPv6, contexto actual. |
| `ip rule show` | RPDB IPv4. |
| `ip -6 rule show` | RPDB IPv6. |
| `ip netns list` | Namespaces nombrados, no todos. |
| `readlink /proc/self/ns/net` | Identificador namespace de proceso. |
| `ss -lnt` | Listeners TCP numéricos. |
| `ss -lnu` | Sockets UDP locales. |
| `ss -4 -lnt` | Listeners IPv4. |
| `ss -6 -lnt` | Listeners IPv6. |
| `ss -s` | Resumen sockets, no estado de firewall. |
| `ss -tan state established` | TCP establecido local, no conntrack. |
| `ss -tan state syn-recv` | Estado TCP, no conclusión de ataque. |
| `sysctl net.ipv4.ip_forward` | Forwarding IPv4 declarado. |
| `sysctl net.ipv6.conf.all.forwarding` | Forwarding IPv6, revisar por interfaz. |
| `sysctl net.ipv6.bindv6only` | Comportamiento v6-only predeterminado, opción socket puede diferir. |

## nftables

Solo lista. Requiere nftables y privilegios para consulta de reglas; sin activar trace. Nombres de tabla/cadena/set del diagrama son ejemplos.

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `nft -h` | Ayuda local. |
| `sudo nft list tables` | Tablas por familia. |
| `sudo nft list tables inet` | Tablas dual stack. |
| `sudo nft list tables ip` | Tablas IPv4. |
| `sudo nft list tables ip6` | Tablas IPv6. |
| `sudo nft list tables bridge` | Tablas familia puente. |
| `sudo nft list tables netdev` | Tablas familia netdev. |
| `sudo nft list ruleset` | Ruleset efectivo visible. |
| `sudo nft -a list ruleset` | Handles, no modificar. |
| `sudo nft -n list ruleset` | Impresión numérica según versión. |
| `sudo nft -j list ruleset` | JSON, no publicar crudo. |
| `sudo nft -s list ruleset` | Impresión stateless (omitir info estado de objetos). |
| `sudo nft list chains` | Cadenas definidas. |
| `sudo nft list sets` | Sets definidos. |
| `sudo nft list maps` | Mapas definidos. |
| `sudo nft list counters` | Contadores nombrados disponibles. |
| `sudo nft list table inet ejemplo_sad` | Tabla ficticia si existe. |
| `sudo nft -a list chain inet ejemplo_sad entrada` | Cadena y handles ficticios. |
| `sudo nft -j list chain inet ejemplo_sad entrada` | Representación JSON cadena. |
| `sudo nft list set inet ejemplo_sad gestion` | Set declarado ficticio, no agregar elementos. |
| `sudo nft list map inet ejemplo_sad destinos` | Mapa ficticio. |
| `sudo nft list counter inet ejemplo_sad web` | Contador ficticio. |
| `sudo nft -j list tables` | Inventario JSON de tablas. |
| `sudo nft -j list chains` | Inventario JSON de cadenas. |

## iptables y conntrack

Listar no cambia reglas; no usar -Z, flush, borrado, restore o edición. Conntrack puede revelar endpoints.

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `sudo iptables -S` | Reglas filter (IPv4). |
| `sudo iptables -S INPUT` | Cadena entrada. |
| `sudo iptables -S OUTPUT` | Cadena salida. |
| `sudo iptables -S FORWARD` | Cadena tránsito. |
| `sudo iptables -t nat -S` | Reglas NAT, no política filter. |
| `sudo iptables -t nat -S PREROUTING` | NAT destino antes de ruta común. |
| `sudo iptables -t nat -S POSTROUTING` | NAT origen posterior a ruta. |
| `sudo iptables -t mangle -S` | Reglas mangle. |
| `sudo iptables -t raw -S` | Reglas raw. |
| `sudo iptables -L -n -v` | Listado filter numérico con contadores. |
| `sudo iptables -L INPUT -n -v --line-numbers` | Entrada con posición, no ID estable. |
| `sudo iptables -L FORWARD -n -v -x` | Contadores exactos, no reiniciar. |
| `sudo ip6tables -S` | Política filter IPv6. |
| `sudo ip6tables -S INPUT` | Entrada IPv6. |
| `sudo ip6tables -S FORWARD` | Forward IPv6. |
| `sudo ip6tables -L -n -v` | Contadores IPv6. |
| `sudo ip6tables -t nat -S` | NAT IPv6 si existe y soportado. |
| `sudo iptables-save` | Exporta texto, no aplica ni escribe por sí mismo. |
| `sudo iptables-save -c` | Incluye contadores; puede revelar reglas. |
| `sudo ip6tables-save` | Exporta IPv6 a stdout. |
| `conntrack -V` | Versión. |
| `conntrack -h` | Ayuda. |
| `sudo conntrack -C` | Total entradas. |
| `sudo conntrack -S` | Estadísticas disponibles. |
| `sudo conntrack -L -p tcp` | Seguimiento TCP, datos sensibles. |
| `sudo conntrack -L -p udp` | Seguimiento UDP, datos sensibles. |
| `sysctl net.netfilter.nf_conntrack_count` | Ocupación si módulo cargado. |
| `sysctl net.netfilter.nf_conntrack_max` | Límite si disponible. |
| `sysctl net.netfilter.nf_conntrack_tcp_timeout_established` | Timeout kernel, no de app. |
| `sysctl net.netfilter.nf_conntrack_udp_timeout` | Timeout UDP, no universal. |

## UFW y firewalld

No habilitar, recargar, desactivar o alterar reglas. Los objetos dependen de distro.

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `ufw version` | Versión. |
| `sudo ufw status` | Estado del gestor. |
| `sudo ufw status verbose` | Políticas y logging. |
| `sudo ufw status numbered` | Orden listado, no borrar por número. |
| `sudo ufw show added` | Reglas añadidas, no todo kernel. |
| `sudo ufw show raw` | Vista reglas, requiere privilegio. |
| `sudo ufw show listening` | Vista listeners y reglas según versión. |
| `sudo ufw app list` | Perfiles de aplicación. |
| `sudo ufw app info OpenSSH` | Perfil si existe, no implica autorización. |
| `firewall-cmd --version` | Versión. |
| `firewall-cmd --state` | Servicio activo. |
| `firewall-cmd --get-active-zones` | Zonas activas/asociaciones. |
| `firewall-cmd --get-default-zone` | Zona por defecto. |
| `firewall-cmd --get-zones` | Nombres disponibles. |
| `firewall-cmd --list-all-zones` | Configuración runtime. |
| `firewall-cmd --permanent --list-all-zones` | Configuración persistente. |
| `firewall-cmd --zone=public --list-all` | Zona runtime nombrada, no asumir activa. |
| `firewall-cmd --permanent --zone=public --list-all` | Contrastar con runtime. |
| `firewall-cmd --zone=public --list-ports` | Puertos explícitos. |
| `firewall-cmd --zone=public --list-services` | Servicios. |
| `firewall-cmd --zone=public --list-rich-rules` | Reglas rich. |
| `firewall-cmd --get-policies` | Políticas soportadas. |
| `firewall-cmd --get-active-policies` | Políticas activas, según versión. |
| `firewall-cmd --info-service=https` | Definición servicio. |
| `firewall-cmd --zone=public --query-service=https` | Estado de un servicio de zona, no prueba alcance. |
| `systemctl status firewalld --no-pager` | Servicio y metadatos. |
| `systemctl status ufw --no-pager` | Estado unidad si existe. |
| `journalctl -u firewalld -n 20 --no-pager` | Eventos acotados, sensibles. |
| `journalctl -u ufw -n 20 --no-pager` | Eventos de unidad, no todo filtrado. |
| `journalctl -k -n 20 --no-pager` | Mensajes recientes kernel; no capturar vivo. |

**Total:** 115 ejemplos. No aplicar cambios de configuración como parte de esta unidad.
