# 7.3 — Policy routing, namespaces, VRF y retorno asimétrico

[Índice](README.md) · [Anterior](02-tablas-rutas.md) · [Siguiente](04-routing-dinamico.md)

**Objetivos:** diferenciar búsqueda por destino de selección por política; reconocer cómo una tabla cambia según contexto, origen y marca; diagnosticar multihoming y rutas de retorno sin imponer simetría como regla universal.

## 1. Cuando la dirección IP destino no basta

Imagina dos salidas WAN de un VPS/servidor ficticio, A y B. Tráfico de una subred de aplicaciones debe usar WAN B para un destino específico, mientras otro tráfico usa WAN A. Una sola tabla con rutas por destino no expresa necesariamente todas condiciones. Policy-based routing (PBR) selecciona comportamiento por atributos adicionales: origen, destino, marca de firewall/paquete, interfaz, VRF, clase de tráfico, reglas según implementación. No representa autorización por sí mismo. La selección ocurre en contexto de red y puede interactuar con NAT y firewall.

Linux RPDB (routing policy database) ordena reglas por prioridad numérica (menor primero). Las reglas pueden consultar tablas, seguir a otra regla conforme a resultado, o terminar con acciones según implementación. En una configuración Linux ordinaria existen reglas para tabla local (prioridad 0), main (32766), default (32767); pueden cambiar según configuración/VRF. No asumir constantes en todas máquinas. El modelo tiene 50 para restricción, 100 para especial, 1000 para principal, no imita defaults reales. Si regla coincide pero no hay ruta en tabla, normalmente se sigue búsqueda; una ruta de tipo unreachable/blackhole tiene resultado terminal, distinto a “”no match””. El modelo no implementa todas las acciones ni supresión/throw.

```mermaid
flowchart TD
 A["Paquete: origen, destino, marca, contexto"] --> R{"Regla coincide?"}
 R -->|No| N["Siguiente regla"]
 R -->|Sí| T["Lookup de tabla"]
 T --> S{"Resultado disponible?"}
 S -->|No| N
 S -->|Sí| F["Aplicar decisión: unicast, descarte, etc."]
 N --> R
```

Nótese que LPM resuelve una tabla, no decide qué tabla consultar. Si la primera tabla coincide una /0 aplicable, puede ganar antes de que otra tabla con /24 se contemple. En Linux, `throw` puede señalizar que tabla no debe producir ruta para ese destino; default no tiene esa semántica. 

Ejemplo offline:
| Prioridad | Selector | Tabla |
|---:|---|---|
| 50 | mark 7 | restricción: unreachable /0 |
| 100 | origen 10.7.2.0/24 | especial: 203.0.113.0/24 por wan2 |
| 1000 | cualquiera | principal: default via wan1 |

10.7.2.8→203.0.113.3 marca0: especial. 10.7.2.8→198.51.100.5 marca0: especial sin ruta, principal. 10.7.1.8→203.0.113.3 marca7: restricción; no fallback. “Marca” es metadato contextual local (no identidad autenticada y no un campo IP estándar end-to-end), no asumir que todo router la recibe. 

## 2. Namespace de red y VRF

Un namespace en Linux puede tener sus propias interfaces, rutas, reglas, sockets y parámetros red. Un veth puede conectar dos contextos de forma virtual. Un bridge puede unir varios enlaces virtuales capa 2; routing entre ellos depende arquitectura. Un contenedor con network namespace distinto puede tener 172.x y usar gateway bridge; el host tiene IP externa y ruta default diferentes. Un proceso puede ver una interfaz llamada eth0 que no es la del host. Mismo 127.0.0.1 en contextos distintos no indica mismo socket. Configuración de DNS, permisos de gestión y publicación cambian según motor/modalidad.

VRF (Virtual Routing and Forwarding) permite separar dominios lógicos de routing; en Linux se pueden asociar dispositivos a VRF y tablas. No confundir VRF con VLAN (segmenta capa de enlace), namespace (aislamiento de recursos OS más amplio), VPN (canal/red virtual), tenant aplicativo (identidad/autorización de datos). Pueden combinarse, ninguna garantiza aislamiento completo si hay rutas compartidas, importación, reglas de interfaz, servicios o permisos incorrectos. Un proveedor de cloud puede asociar subredes a tablas, aplicar next hop gestionado y políticas aunque VM no vea dispositivo físico. Necesita evidencia del plano cloud autorizado y de VM.

## 3. Source address selection y múltiples IP

Al iniciar conexión, OS debe elegir IP origen válida y ruta compatible. Si socket liga IP concreta, esa dirección condiciona. Preferencia src de rutas, dirección local, alcance, familia, políticas IPv6, interfaz y aplicación influyen. En multihoming, una dirección origen de WAN B saliendo por WAN A puede violar política de proveedor o no recibir respuesta. NAT posterior puede modificar origen. No asumir que IP vista por servicio remoto coincide con IP de interfaz local. Si DNS resuelve AAAA mientras A también existe, cliente puede intentar ambas familias de acuerdo con su política; falla parcial v6 puede añadir demora o causar comportamiento distinto entre clientes. 

Ejercicio conceptual: host con dos IP de salida. Ruta default wan1; app liga wan2. Si tabla según origen no tiene trayectoria consistente, resultado no se arregla necesariamente con añadir otra default de misma métrica. Define qué redes y origen deben usar cada salida, retorno esperado y tratamiento NAT. Verifica en no producción y bajo plan rollback.

## 4. Reverse path filtering y antisuplantación

Filtrado de origen busca rechazar paquetes con origen incompatible con rutas/políticas esperadas. Reverse path validation estricta puede exigir que mejor ruta de retorno corresponda a interfaz de entrada; flexible puede aceptar si existe ruta de retorno sin misma interfaz, con detalles OS. uRPF puede implementarse en routers; `rp_filter` de Linux afecta validación IPv4 bajo semántica kernel específica y no equivale a toda política de origen. En multihoming/asimetría legítima, configuración estricta puede descartar legítimos. Desactivarla indiscriminadamente reduce protección: investigar rutas, política y arquitectura; si se requiere ajuste, debe diseñarse con responsable y pruebas, no en este módulo. El valor efectivo Linux puede depender de configuración global/interfaz; marcas y `src_valid_mark` pueden influir. IPv6 usa otros mecanismos. 

Antispoofing en borde, control de anuncios y listas autorizadas son defensas distintas de cifrado/autenticación. Una IP origen aparente no identifica persona. ACL que permite una subred aporta limitación de exposición, no sustituye aplicación/mTLS/identidad.

## 5. Método para diagnosticar retorno

- Define par de endpoints (IP, protocolo/puertos) y observador: namespace, VRF, tabla, interfaz y hora.
- Obtén decisión de ruta por origen/destino en ambos extremos propios autorizados (sin enviar paquetes salvo práctica permitida).
- Identifica next hop, estado vecino, ACL/firewall, traducción y estado de conexión.
- En red asimétrica, correlaciona ambos sentidos usando tuplas antes/después de NAT y registros del servicio.
- Si salida es sí y retorno no, hipótesis incluyen ruta faltante, source validation, filtro stateful, traducción expirada, dirección origen incorrecta, ACL. No atribuir a ataque.
- Nunca resolver haciendo públicos puertos o desactivando filtrado. La próxima unidad trabaja políticas y aislamiento.

**Práctica:** [07-B](laboratorios/07B-politica.md). **Fuentes:** R77, R87–R89, R92.
