# Anexo F — Recetas de diagnóstico técnico por evidencia

Solo laboratorio autorizado, sin escanear, renovar leases, alterar DNS, mantener servidores de prueba expuestos o enviar datos reales. Consultar siempre el registro de alcance. Las recetas amplían 6.12; no constituyen instrucciones para cambiar producción.

## 1. TCP no conecta
- Define endpoint y familia esperados, contexto host/contenedor, dirección de escucha y responsable.
- Observa listener propio en anexo A. Un bind 127.0.0.1 solo del namespace no sirve desde otro, wildcard no es solución automática.
- Correlaciona registros de error local, políticas y logs autorizados; distingue fallo inmediato de espera y no deduce ataque.
- Reproduce flujo normal únicamente con 06-B en loopback; documenta qué sí prueba.

## 2. TCP conectado pero lento
- Separa RTT estimado, retransmisión, rwnd/cwnd, cola y app. Obtén métricas autorizadas sin carga inducida.
- Estima BDP con unidades coherentes; no modifica buffers por el cálculo.
- Si TIME-WAIT, revisar tasa de conexiones y reutilización; CLOSE-WAIT persistente, ciclo descriptor.
- Diagnóstico no es "más hilos" por defecto: valida pool, plazos, CPU/memoria.

## 3. DNS cambio no visible
- Comprueba resolver efectivo del proceso y tipo A/AAAA, distingue error/timeout.
- Revisa registro y TTL previo en documentación/control de cambios; no purgar caché indiscriminadamente.
- Simula con 06-E y documenta ventana de coexistencia y rollback de un cambio futuro autorizado.
- DNS correcto no asegura TLS/nombre o conectividad.

## 4. DHCP y enlace
- Observa lease conocido, máscara/router/DNS, interfaz y rutas. No renovar en sesión remota de administración.
- Contrasta estado T1/T2/expiración con reloj y logs; comportamiento de OS varía.
- Si link-local IPv4, analiza enlace, VLAN, relay y pool; no iniciar servidor DHCP de prueba en LAN.
- IPv6: revisar RA/ND y DHCPv6 según rol, no asumir gateway desde lease.

## 5. TLS falla
- Identifica si fallo antes de TLS, certificado o protocolo de aplicación; aquí no realizar prueba TLS activa.
- Solicita evidencia autorizada de nombre SAN, cadena/fechas/CA, hora y ALPN, y de quién termina TLS.
- No ignorar certificado; distinguir h2/h3 y backend interno.
- Planifica corrección con titular y validar en no producción.

## 6. HTTP 401/403/404/405
- Identifica si código viene de proxy o backend. Contrasta contrato y request ID.
- Verifica identidad y permiso esperado sin exportar tokens. 404 no necesariamente prueba inexistencia.
- Método 405 y Allow ayudan; practicar con 06-G en loopback.
- No otorgar permisos amplios para pasar diagnóstico.

## 7. HTTP 502/504
- Revisar proxy→upstream, estado de app, resolución interna y plazos en ambos lados.
- 502 puede ser conexión o respuesta inválida según proxy; 504 espera upstream.
- Compara métricas DB/pool/RAG y logs correlacionados, sin copiar payload.
- Para una operación no idempotente que quedó incierta, consulta estado transaccional por canal autorizado; no retry ciego.

## 8. HTTP/3 no negociado
- Comprueba solo documentación/config y métricas autorizadas de versión, ALPN, soporte y política UDP.
- No abrir 443/UDP indiscriminadamente; considerar camino, NAT, PMTU y certificados.
- Fallback h2 funcional no prueba que HTTP/3 funcione; no inferir por puerto.
- Modelo 06-H explica diferencia HOL pero no prueba rendimiento real.

## 9. PCAP y ACK
- Solo generar el fixture 06-I, comprueba 13 tramas, filtros de anexo C.
- Distingue absoluta/relativa, bytes IP/TCP/HTTP; verifica sumas y límites.
- Los timestamps fueron inventados; no calcular RTT real.
- Un disector puede clasificar con heurísticas; anotación de anomalía no implica intención.

## 10. Informe de latencia
- Separa mediciones acumuladas de intervalos y caso de conexión nueva/reutilizada.
- Identifica si proxy, TLS, QUIC o redirección alteran comparabilidad.
- Establece métricas por tipo de solicitud y errores; ejemplo 06-J sin carga.
- Preserva privacidad y especifica datos, ventanas, versión, método y límites.
