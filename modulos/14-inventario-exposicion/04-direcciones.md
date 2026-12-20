# 04. Interfaces, direcciones, namespaces y alcance de un bind

## Objetivos

Interpretar dirección local, familia y namespace sin confundirlos con alcance externo. Modelar IPv6, loopback, wildcard y redes de administración.

## 1. Interfaz con contexto

Una interfaz tiene índice y nombre dentro de namespace, direcciones/prefijos, estado administrativo/enlace, pertenencia a bridge o VRF, rutas, MTU. El nombre puede cambiar, índice tiene significado local y temporal. Un host tiene varias interfaces físicas, virtuales o túneles; contenedor puede tener vista propia. Loopback de un namespace no es loopback de otro. Socket ligado a 127.0.0.1 dentro de contenedor no acepta automáticamente peticiones a loopback del host.

Un endpoint se representa por (namespace, familia, dirección local, protocolo, puerto). Para exposición agregar zona, traducción previa, ruta y política efectiva. IP de destino efectiva puede diferir de publicación NAT. El namespace es límite lógico de vista y recursos, no garantía absoluta de aislamiento: depende de mecanismos y privilegios.

| Dirección/prefijo | Clase | Límite |
|---|---|---|
| 127.0.0.1 / ::1 | loopback | por namespace, no identidad de proceso |
| 0.0.0.0 / :: | no especificada en bind | no destino de servicio |
| 10/8, 172.16/12, 192.168/16 | RFC 1918 | puede ser enrutable vía VPN |
| 100.64/10 | espacio CGN | no RFC 1918 |
| fe80::/10 | enlace local | scope/interfaz |
| fc00::/7 | ULA IPv6 | rutas internas posibles |
| 192.0.2/24, 198.51.100/24, 203.0.113/24, 2001:db8::/32 | documentación | no destinos de prueba |

Direcciones privadas pueden ser alcanzables por VPN, proxy, túnel, gateway, forwarding o NAT; dirección global podría no tener ruta o estar filtrada. is_private e is_global en ipaddress describen clasificación según versión, no alcanzabilidad. [direcciones.py](codigo/direcciones.py) usa categorías explícitas; no infiere alcance de otras.

## 2. Semántica de bind

bind asocia socket a dirección local y puerto (cero solicita efímero). listen activa cola TCP. Bind exacto pretende aceptar destino esa dirección; wildcard suele abarcar direcciones de esa familia dentro del namespace, sujeto a SO/opciones/políticas. El modelo admite() compara protocolo, namespace, puerto y dirección; no verifica asignación de IP, ni rutas ni firewall. SI es coincidencia simbólica, no accesibilidad.

AF_INET6 en :: con IPV6_V6ONLY desactivada puede aceptar IPv4-mapped; activada no. El valor depende de opciones/SO, no suponer de ::. Si no se conoce, indeterminado para destino IPv4. IPv4-mapped explícito y link-local sin scope id se devuelven indeterminados: el modelo no reproduce todo kernel. No se crea wildcard real. IPv6 requiere política independiente; proteger IPv4 no demuestra protección IPv6.

TCP 5432 y UDP 5432 son objetos distintos; UDP no tiene estado LISTEN TCP, puede recibir datagramas vía bind. Puerto puede repetirse en IPs/namespaces diferentes. Reutilización depende de SO/opciones. Socket Unix tiene path o nombre abstracto, no puerto IP; su acceso depende de permisos y namespace. Un servicio sin puerto IP puede tener superficie por socket Unix.

## 3. Razonar de extremo a extremo

Ejemplo simbólico API Bind(N-APP,127.0.0.1,8080,tcp). Coincide con loopback solo en N-APP. Proxy mismo namespace podría usarlo en diseño autorizado; si vive en N-PROXY diferente requiere red no inferida. Un bind local puede ser publicado por proxy, así que «loopback» de socket no demuestra ausencia de exposición lógica. Wildcard no demuestra accesibilidad desde Internet sin camino permitido. Una ruta tampoco demuestra escucha. Para comprobar política efectiva se revisa la interfaz correcta y el punto de aplicación antes/después de traducción.

En una tabla por zona, distingue acceso esperado, bind observado, alcance modelado y resultado de aplicación. Para IPv6, registrar dirección y familia, prefijo, scope y V6ONLY cuando corresponda. No normalizar IPv6 a IPv4 por conveniencia o perder reglas diferenciadas de red. Las direcciones del curso son documentación.

**Práctica:** [Laboratorio C](laboratorios/C-direcciones.md). Modela destino exacto, otra IP, otro namespace/protocolo y V6ONLY desconocido. **Fuentes:** R209–R212. [Siguiente](05-sockets.md).
