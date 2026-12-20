# 08. Docker y Compose: puertos declarados, publicados y efectivos

## Objetivos

Distinguir puerto interno, publicación en host, redes de Docker y alcance externo. Interpretar declaraciones sin levantar containers ni cambiar reglas globales.

## 1. Cuatro objetos diferentes

1. EXPOSE o expose: metadato/intención sobre puerto interno. No equivale por sí mismo a publicación en host.
2. Listener del proceso: socket efectivo dentro del namespace.
3. Mapeo host: dirección y puerto del host con destino a puerto de contenedor, según modo de red.
4. Accesibilidad efectiva: rutas, políticas, traducciones, otros intermediarios y autorización.

Un backend puede escuchar dentro de bridge y ser accesible a otros servicios de esa red aunque no tenga port mapping. Una API puede no publicar nada directamente y estar disponible por proxy publicado. Un volumen o socket Unix compartido es otra superficie no representada por ports. Docker/Compose no son controles de autorización de aplicación por sí mismos; separar redes y RBAC.

La documentación Docker indica que publicar sin especificar dirección normalmente usa todas las direcciones del host, sujeto a configuración del daemon/red y modo. En el inventario se requiere comprobar intención y runtime. Incluso un bind a loopback debe contrastarse con versión y configuración: Docker documenta que versiones anteriores a 28.0.0 tenían una condición en que otros hosts del mismo segmento de capa 2 podían alcanzar puertos publicados a localhost. No tratar loopback publicado como garantía universal. Verificar versiones y políticas, actualizar bajo proceso de cambio. No reproducir esa condición.

## 2. Matriz de análisis estático (no desplegable)

| Servicio | Puerto contenedor | Dirección/puerto host declarados | Lectura |
|---|---:|---|---|
| proxy | TCP 443 | IPv4/IPv6 según política perimetral | publicación esperada, no verificada |
| api | TCP 8000 | ninguno | sin publicación declarada, no implica inaccesibilidad interna |
| panel de aula | TCP 3000 | 127.0.0.1:3000 | intención local, revisar runtime |
| bd | TCP 5432 | ninguno | acceso por red de datos autorizada |
| cache | TCP 6379 | ninguno | dependencia de app, no pública |

Esta matriz no se convierte en docker run ni Compose ejecutable. No contiene imágenes reales, credenciales, volúmenes ni cambios a hosts. Puerto interno no exige mismo puerto host; si servicio cambia puerto interno, proxy y reglas deben revisarse. Un mapeo de puerto no prueba que destino escucha.

## 3. Modos y semanticidad

El ejemplo [publicaciones.py](codigo/publicaciones.py) se restringe a declaraciones bridge NAT, registra host, servicio, protocolo, IP host (opcional) y puerto interno/host. Clasifica intención loopback, wildcard, específica; si falta dato, indeterminado. En redes routed, host networking, rootless o configuración específica, semántica cambia: se declara fuera de modelo. Host networking comparte namespace de host en plataformas soportadas y no se interpreta como bridge con NAT; un socket real debe inventariarse donde corresponda. No inferir comportamiento de Docker Desktop desde Linux.

NAT/DNAT/PAT pueden ser gestionados por reglas del motor sin un proceso escuchando en el host para cada puerto; ver solo ss del host no permite concluir todo. Se debe distinguir paquetes destinados a socket local, forwarding hacia bridge, y filtrado en cadenas/puntos de control aplicables según backend y versión. Docker puede crear reglas de firewall, por lo que revisar solo una capa de política del host es insuficiente. No alterar reglas, no desactivar controles, no reproducir accesos externos. Módulo 22 profundizará en aislamiento y configuración efectiva.

Solapamiento: dos mapeos del mismo host, familia, protocolo y puerto pueden competir; wildcard y específico pueden solaparse según runtime. IPv6 :: con IPv4 puede ser ambiguo. Dos hosts o TCP/UDP distintos no compiten en el criterio simplificado. No afirmar que el kernel rechazará necesariamente por opciones/sistema; revisar configuración efectiva del entorno autorizado.

## 4. Inventario de Compose

Un archivo Compose puede tener profiles, overrides, interpolación y redes distintas. Versión final aplicada no necesariamente manifiesto analizado; una variable podría cambiar bind/puerto, pero no debemos volcar entorno que contiene secretos. Los campos relevantes son servicio, digest/imagen, puertos declarados, publicación efectiva, network mode, IDs de red y pertenencia a zonas, build y fecha. No ejecutar inspect completo, ya que puede incluir variables y datos sensibles. El anexo de referencia muestra consultas dirigidas a campos de un objeto de laboratorio ya conocido; no se ejecutó Docker.

Para comparar dos despliegues se conserva identificador de servicio y relación de instancias/artefactos; nombre de contenedor puede cambiar. Revisar que la población cubierta corresponda a todos los servicios/replicas de esa versión. Un contenedor no visible desde un namespace no necesariamente detenido. Una imagen con tag mutable no garantiza equivalencia del contenido.

## 5. Remediación como decisión

Una publicación no aprobada de servicio interno es candidato de revisión de política: identificar responsable, confirmar intención y runtime, definir corrección y prueba de acceso legítimo (proxy/API) y denegación donde corresponda. No borrar container ni cambiar firewall automáticamente. Una eliminación ad hoc de publicación puede romper servicio legítimo. El procedimiento de módulo 13 exige retest y rollback. No se realizan cambios en esta unidad.

**Práctica:** [Laboratorio G](laboratorios/G-publicaciones.md). Compara mapeos ficticios wildcard/loopback y ausencia; explica por qué un puerto no implica alcance. **Fuentes:** R217–R218. [Siguiente](09-cloud.md).
