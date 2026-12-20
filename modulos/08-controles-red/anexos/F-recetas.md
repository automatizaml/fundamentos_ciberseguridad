# F — Doce recetas de diagnóstico y diseño por evidencia

[Índice](../README.md) · [Linux](A-linux.md) · [Plataformas](B-plataformas.md) · [VPN](C-vpn.md) · [Contenedores](D-proxy-contenedores.md) · [Python](E-python.md)

No realizar pruebas contra servidores reales ni abrir puertos. Emplea modelos/fixtures y consultas de inventario autorizadas en tu contexto local. Una receta produce hipótesis, evidencia, límite y propuesta reversible, no un cambio automático.

| Nº | Síntoma | Evidencia y comprobación | Interpretación / siguiente decisión |
|---:|---|---|---|
| 1 | Regla allow existe pero cae en default/deny | Regla y posición, cadena, prefijo/familia, auditor del laboratorio B | Puede estar oculta, paquete no pertenece al hook o regla trata otra tupla. No invertir orden real sin plan |
| 2 | HTTPS no responde por una interfaz | Contrato, listener ss -lnt, ruta/contexto, firewall cloud, regla local, retorno | Timeout no demuestra firewall; localizar evidencia del tramo antes de proponer cambio |
| 3 | Sesión falla tras inactividad | Simular t=30 en estado.py; observar tiempos de proxy/estado local autorizado | Distinguir NAT, conntrack, TLS, aplicación. No borrar tabla ni ampliar timeouts ilimitadamente |
| 4 | SSH operativo solo por VPN | Prefijo, peer autorizado, último handshake, flujo interior y listener | Handshake no prueba SSH; si no se requiere SSH público, mantener contrato de gestión |
| 5 | Handshake VPN pero app grande falla | Rutas interior/exterior, familia, cálculo MTU, PMTU, dependencia app. Usar módulo 07 | Hipótesis MTU, rutas asimétricas y timeout. No cambiar MTU ciegamente |
| 6 | Una publicación Docker contradice política UFW | docker port / inspect acotado, backend, NAT, forward, IPv6, cloud | Examinar dirección pre/post DNAT. No deshabilitar reglas gestionadas ni asumir INPUT |
| 7 | Tráfico lateral a datos | Matriz requerido/prohibido/extra con segmentacion.py | Diferenciar flujo directo, compromiso de app, acceso por credencial. Proponer aislar por recurso |
| 8 | Proxy recibe IP de cliente extraña | Modelo de peer confiable e IP regenerada; revisar cadena de confianza | Cabecera aportada no es identidad. No confiar en todo XFF ni enviar cargas a servicio real |
| 9 | 502 o 504 al firmar | Logs por tramo, estado negocio, timeout y operación idempotente | No reintentar POST automáticamente ni abrir DB. Conservar evidencia sin documentos |
| 10 | 429 o usuarios compartidos bloqueados | Token bucket del lab H, costos, cuota tenant, alcance de instancias | IP compartida puede afectar equidad; diseñar límites separados y control de recursos |
| 11 | VPN y edge permiten, PDP deniega | Fixture eventos s1, condición tenant o MFA, vigencia, PEP | Denegación correcta puede coexistir con TCP/TLS permitido. No conceder por ubicación |
| 12 | Aparece flujo no previsto IT→OT | Diagrama, matriz de zonas/conductos, inventario documental, owner OT | Escalar evaluación de impacto y seguridad funcional. No escanear, desconectar ni cambiar controladores |

## Plantilla de reporte

1. Contexto y propietario, servicio, versión, alcance, momento y naturaleza de evidencia (simulada vs consulta).
2. Contrato de flujo: origen, destino, protocolo, puerto/familia, direction, identidad/tenant, requerido/prohibido, retorno.
3. Punto de control observado, regla/decisión y resultado medible; distinguir afirmación de evidencia.
4. Hipótesis primaria y alternativa; prueba positiva y negativa *planificadas* con resultados esperados.
5. Propuesta revisable: cambios mínimos, ventana, responsable, recuperación y criterio de aceptación. En OT incluir seguridad funcional.
6. Limitaciones: herramientas no presentes, permisos, logs incompletos, datos redactados, versiones, qué NO se ejecutó.
