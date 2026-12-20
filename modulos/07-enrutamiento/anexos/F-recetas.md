# F — Diez recetas de diagnóstico por evidencia

[Índice](../README.md) · [Ruta Linux](A-rutas-linux.md) · [Plataformas](B-plataformas-diagnostico.md) · [PCAP offline](C-pcap-filtros.md) · [NAT y contenedores](D-nat-contenedores.md)

La receta comienza con una observación, no con un cambio. En los pasos de consulta solo se emplean sistemas propios autorizados, direcciones ficticias como ejemplo o la tabla local: sustituir por un destino de un laboratorio propio aislado, jamás probar las direcciones de documentación por Internet. Las consultas de netfilter y Docker requieren autorización y pueden revelar metadatos sensibles. No publicar resultados sin redacción.

| Caso | Evidencia y método | Criterio y acción documental |
|---|---|---|
| 1. Red equivocada por LPM | Comparar prefijos conectados, VPN y ruta default; `ip -4 route show table all`; modelar con `lookup()` | El /26 gana al /24 aun con métrica mayor; proponer ajuste de direccionamiento y revisión de ida/retorno, sin aplicar |
| 2. Dos interfaces, ruta distinta por origen | `ip rule show`, rutas por tabla, ubicación del proceso y namespace; modelo `resolver()` | No basta con listar main; identificar selector y prioridad que elige tabla; validar retorno y política |
| 3. Ruta de descarte | Consultar tipos de ruta y prefijo; repetir caso /32 del laboratorio A | La existencia de una coincidencia no implica reenvío; documentar descarte deliberado o error y propietario |
| 4. Enlace alternativo no converge | Simular pérdida de arista del grafo, comparar costos 25 y 40; documentar RIB/FIB y tiempos | Dijkstra calcula camino, no mide convergencia, sesiones ni políticas reales; preparar prueba aislada y rollback |
| 5. Sesión pierde conectividad tras inactividad | Usar reloj inyectado NAT, expirar a 30 s; en host autorizado observar estado conntrack local, sin borrarlo | Distinguir timeout NAT, cliente, firewall, balanceador y aplicación; correlacionar mismo flujo y reloj |
| 6. Servicio publicado, cliente no llega | Comparar listener con `ss -lnt`, publicación con `docker ps` y `docker port` propios, ruta, políticas y logs; DNAT modelado | La traducción no concede acceso; incluir familia, interfaz, filtro, forwarding, retorno, estado y autorización de app |
| 7. IP WAN compartida | Clasificar etiqueta WAN de un diagrama frente a RFC 1918/RFC 6598, contrastar con información contractual del operador | Si hay CGN, redirección local no basta; valorar arquitectura privada/autorizada, no intentar atravesar restricciones; no consultar IP pública externa |
| 8. Ping sin respuesta, HTTPS operativo | En evidencia ficticia, separar fase ICMP de prueba de transporte; interpretar tipo/código y contexto | No concluir equipo apagado; distinguir filtros, pérdida, límites de tasa y respuesta; conservar evidencia y alcance |
| 9. Se abre sesión pero carga grande falla | Calcular cabeceras y PMTU, inspeccionar fixture PCAP #5/#6; distinguir DF y error ICMP; comparar logs de tamaño sintéticos | Formular hipótesis PMTU, proxy, límite de petición o timeout; no bajar MTU a ciegas; diseñar validación reversible |
| 10. Proxy 502/504 en operación de firma | Distinguir TCP/TLS frontend, tramo backend, respuesta HTTP, ID correlación y tiempo; analizar evidencia sintética con `analizar()` | Un timeout no confirma rollback; definir consulta de estado e idempotencia; no reintentar POST con efectos sin contrato |

## Plantilla de informe

1. Dueño, alcance, horario, versión de herramientas y contexto de red (host/VM/namespace/familia).
2. Diagrama de ida y retorno, prefijos, puertos y traducciones; identificar puntos de política.
3. Hecho observado, comando de **consulta** o artefacto sintético, fecha, resultado y limitaciones.
4. Hipótesis alternativas; qué evidencia las distingue y quién autoriza obtenerla.
5. Cambio propuesto (no ejecutado aquí), responsable, condición de éxito, mecanismo de recuperación.
6. Información a redactar: IP reales, IDs de clientes, nombres internos, tokens, URLs, contenido de documentos y logs sensibles.
