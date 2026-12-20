# 8.9 — Segmentación, microsegmentación, Docker y Kubernetes

[Índice](README.md) · [Anterior](08-waf-limites.md) · [Siguiente](10-zero-trust.md)

**Objetivos:** separar zonas, contratos directos y políticas east-west; prever diferencias de publicación Docker y política de pods; revisar aislamiento sin alterar host.

Segmentación crea límites entre funciones; puede usar VLAN y subredes, namespaces, redes de contenedores, firewalls, VRF u otros mecanismos. Una VLAN separa dominios de enlace, no es por sí misma política de L3; un router o bridge puede permitir comunicación según configuración. DMZ es zona intermedia para servicios expuestos; comprometer un proxy no debería permitir conexiones arbitrarias a DB o administración. Microsegmentación aplica decisiones más granulares por workload, etiqueta, identidad, puerto, dirección y contexto. No es crear miles de VLAN sin contrato y gobierno.

## Matriz de flujos SAD

| Origen | Destino | Servicio | Decisión y justificación |
|---|---|---|---|
| Internet | Proxy | HTTPS TCP443 | permitir servicio publicado |
| Proxy | App | API TLS TCP8443 | permitir origen y workload aprobados |
| App | Datos | PostgreSQL TLS TCP5432 | permitir credencial DB mínima |
| Gestión | App | SSH TCP22 | solo gestión autorizada |
| Backup | Datos | respaldo lectura, mecanismo definido | flujo específico según diseño |
| Proxy | Datos | TCP5432 | denegar, independencia |
| Datos | Internet | HTTPS arbitrario | denegar, egress controlado |
| App | Gestión | SSH | denegar |
| Otros | Otros | no declarados | denegar por defecto |

La matriz expresa intentos de conexión nueva, el retorno requiere estado/política correspondiente. Basarse en servicios específicos, no en que dos zonas «se conocen». No inferir A→C por existencia A→B y B→C: si B es proxy/app, son operaciones distintas; si B reenvía tráfico, examinar forwarding. Si B se compromete, puede usar acceso autorizado de B→C; analizar ese riesgo y permisos por aplicación.

[segmentacion.py](codigo/segmentacion.py) compara conjunto de aristas directas observadas/declaradas con requeridos y prohibidos. Restas de conjuntos identifican faltantes, prohibidos y extras sin justificación. No prueba transitividad, dirección de IP, NAT, listeners ni tráfico real. En el fixture falta backup→datos y sobra proxy→datos. Para política total deben revisarse los extras, no limitarse a buscar prohibidos explícitos.

## Docker en Linux

Un contenedor tiene su propio namespace de red en modos habituales bridge; comparte kernel con host. En una red bridge, contenedores conectados pueden acceder a servicios visibles entre sí según reglas/aplicaciones; publicar puerto permite acceso externo según binding, modo de gateway y otras políticas. EXPOSE en imagen es documentación, no publicación. Un publish host:puerto→container:puerto altera recorrido: puede pasar por DNAT + forward, no típicamente por input local. Binding a loopback puede limitar acceso directo con particularidades de versión/configuración; verificar versión y políticas, no inferir que un string 127.0.0.1 siempre es suficiente. No usar modo host para «resolver» conectividad, pues cambia aislamiento y binding.

Documentación Docker indica backend iptables por defecto para networking Linux, con soporte nftables introducido en Engine 29 y marcado experimental en documentación consultada. Docker crea reglas necesarias para redes bridge; no editar las reglas gestionadas por Docker. En backend iptables, DOCKER-USER se procesa antes de cadenas Docker de forwarding; el paquete ya pudo sufrir DNAT, por lo que destino observado difiere del externo original. Con nftables no existe una equivalente cadena DOCKER-USER gestionada por Docker; usa cadenas base propias y prioridades que deben diseñarse según versión. No extrapolar sintaxis; el backend nftables documentado no apoya todas las modalidades (p. ej., Swarm overlay). UFW y publish pueden tener interacción que deja exposición no prevista; revisar ruleset, mapeo, binding, política cloud y listener.

Diseño conceptual Compose: proxy participa en red ingreso y app, aplicación en app y datos, DB solo datos. No publicar DB ni puertos admin por defecto. Backend no necesita puertos publicados si proxy llega por red privada. Un contenedor conectado a dos redes puede acceder a ambas, por tanto es punto de confianza; no debe reenviar arbitrariamente. Una red internal limita conectividad externa según implementación, no sustituye identidad ni controla todo egress de un miembro con otras redes. No se despliega ni ejecuta contenedores.

## Kubernetes

NetworkPolicy expresa conexiones permitidas por selectores de pods, namespaces e IP blocks para L3/L4 según plugin. Requiere CNI que implemente política; objeto creado sin enforcement no aísla. En una dirección, pod seleccionado queda aislado de la dirección relevante y las políticas allow se combinan de forma aditiva; para conexión desde un pod aislado egress a otro aislado ingress ambos deben permitir. El retorno de flujo permitido se trata de acuerdo con implementación/política. Default deny se expresa seleccionando pods y tipo sin permitir tráfico, pero debe diseñar DNS y dependencias. No es regla first match ni bloquea por URI; hostNetwork, NAT y orden en servicio pueden depender del CNI/versión. Ingress/Gateway API decide exposición HTTP/TLS según controlador; no sustituye NetworkPolicy ni autorización app. La documentación recomienda Gateway para nuevos diseños y señala Ingress congelado; no significa que desaparezca. Se estudian contenedores en módulo 22.

## Validación

Comparar declaración con inventario, listeners, publicaciones, permisos y rutas. Buscar camino directo no previsto, allowed por etiquetas demasiado amplias y redes de gestión/backup. Preguntar qué ocurre si proxy o app se comprometen. Diseña tests positivos y negativos sintéticos. No lanzar contenedores ni kubectl contra cluster ajeno; las consultas opcionales de anexo D requieren contexto propio autorizado.

**Prácticas:** [08-D](laboratorios/08D-segmentacion.md), [08-K](laboratorios/08K-arquitectura.md). **Fuentes:** R90, R101, R110.
