# Lección 16 — DNS, proxy, balanceadores, TLS, WAF y protección DDoS

[Índice](README.md) · [Anterior](15-metadata.md) · [Siguiente](17-objetos.md)

Un front door público termina o transporta tráfico hacia servicios internos. DNS localiza endpoint; TLS autentica identidad y protege canal; balanceador distribuye conexiones según health y políticas; reverse proxy termina HTTP/TLS y aplica routing; WAF evalúa reglas de HTTP; DDoS requiere capacidad/mitigación de capa red y aplicación, no sólo un contenedor. Servicios gestionados tienen responsabilidades/limits propios. No confundir WAF con autorización por objeto ni garantía contra todas entradas. Parte del riesgo es eludir proxy mediante IP/backend directo si está publicado; diseña ruta pública exclusivamente al edge autorizado y verifica reglas de origen y listener.

~~~text
DNS -> TLS/edge + rate controls -> load balancer
                                  -> API A (private)
                                  -> API B (private)
                                   -> DB / object private
~~~

Para TLS, consulta SNI/SAN, caducidad, renovación y ownership de DNS; guarda clave TLS en mecanismo autorizado, no build image; usa protocolo soportado y redirección según aplicación. Health check necesita endpoint mínimo sin datos sensibles y no debe causar carga elevada. Cuando el edge propaga IP/headers, backend sólo confía en proxies definidos, no cualquier header de cliente. Rate limit por token/tenant/IP según riesgo y privacidad, además tamaño de upload. Para Firmatraza PDF grandes, acota request body y tiempo; no aceptar límites infinitos ante errores. Para Deepquery, controla concurrencia y costo LLM además de CPU.

Si solo un VPS, Nginx puede actuar como terminador y proxy; no equivale a balanceador multi-AZ. Planifica renovación, logs, backup de configuración sin secretos y prueba staging; evita publicar API/DB directamente. El modelo flujos exige HTTPS Internet->edge y niega DB externa. No consulta DNS, servicios ni mitiga DDoS real.

## Práctica y evidencia

- [Laboratorio 11: flujos](laboratorios/11-flujos.md) · [Código](codigo/flujos.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R634, R635, R636 en el [catálogo de fuentes](../../docs/referencias.md).
