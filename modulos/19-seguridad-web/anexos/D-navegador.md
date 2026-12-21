# Anexo D — Protocolo de verificación en navegador (no ejecutado)

[Índice](../README.md)

Los ensayos ASGI no aplican reglas de navegador. Este protocolo complementa, no reemplaza, las pruebas locales. Sólo usar un staging propio y autorizado, con cuenta y documentos ficticios, sin terceros ni datos reales, y registrar versión exacta de navegador, revisión de código, política efectiva y fecha. No pegar código arbitrario en consola, no cambiar configuraciones de seguridad ni seguir enlaces externos. El módulo no incluye un staging desplegable con autenticación real; estas pruebas requieren construir ese entorno y una suite controlada.

| Caso | Observación/prueba | Oráculo |
|---|---|---|
| N01: Origen real | Network: URL, scheme, host, puerto; comparar el documento y API de staging. | Dos hosts con distinto origen incluso si el sitio coincide. |
| N02: Contextos DOM | Elements: buscar el nodo de texto inerte de aula. | Se ve texto, no atributos o nodos nuevos interpretados. |
| N03: Navegación | Inspeccionar el href resuelto de una sola referencia aprobada. | Destino exacto de la política; no se sigue URL no aprobada. |
| N04: Bloques ricos | Comparar elementos creados con la lista permitida. | Sólo nodos y atributos del modelo. |
| N05: CSP efectiva | Network: response headers del documento, no sólo API. | Política efectiva, no únicamente report-only. |
| N06: CSP diagnóstico | Console: revisar mensajes sobre recursos de la propia página. | Investigar cada rechazo, sin desactivar CSP para resolverlo. |
| N07: Nonce | Comparar dos respuestas propias, sin guardar el valor. | Nonce distinto cada respuesta, coincidencia en recursos autorizados. |
| N08: Cookies | Application/Storage: mirar atributos, ocultar valores. | Secure, HttpOnly, SameSite, ámbito y expiración coherentes. |
| N09: CSRF positivo | Acción inocua propia con formulario permitido. | Respuesta exitosa y cambio único esperado. |
| N10: CSRF negativo | Caso de prueba propio, sesión fixture y token ausente. | Denegación y estado sin modificación. |
| N11: Fetch Metadata | Network: observar Sec-Fetch-Site, Mode y Dest de la solicitud de prueba. | Coincide con el origen y tipo de operación previsto. |
| N12: Preflight | Network: observar OPTIONS generado por flujo permitido. | Método, encabezados y origen solicitados coherentes. |
| N13: CORS permitido | Network: examinar Access-Control-Allow-Origin y Vary. | Origen exacto, credenciales sólo si necesarias. |
| N14: CORS denegado | Caso aislado definido por suite de staging, sin datos reales. | Navegador no entrega datos; verificar servidor y estado por separado. |
| N15: Descarga | Network: revisar Content-Type y Content-Disposition del fixture. | Nombre generado, attachment y nosniff cuando corresponda. |
| N16: Caché | Network: volver a cargar tras revocación de sesión fixture. | No se devuelve recurso privado de otro contexto. |
| N17: Frames | Elements y Network: revisar sandbox y frame-ancestors. | Sólo marcos previstos; aislamiento explícito. |
| N18: postMessage | Prueba instrumentada sobre mensajes inertes del propio fixture. | Origen, fuente, esquema y efecto según contrato. |
| N19: Disponibilidad | Network: tiempo y tamaño de solicitudes propias de prueba. | Dentro del presupuesto sin ejecutar carga masiva. |
| N20: Cierre de sesión | Expirar sesión fixture; volver a ruta autorizada por prueba. | Rechazo y UI no reutiliza respuesta privada. |
| N21: Workers | Application: inspeccionar service workers del staging, sin cambios. | No existe caché de documento privado fuera de política. |
| N22: Reporte | Capturar sólo atributos, estados y versión de navegador; redactar datos. | Trazabilidad suficiente sin secretos o contenido documental. |

**Interpretación:** el panel Network puede mostrar una respuesta que JavaScript no puede leer. Una acción denegada debe verificarse en estado persistente y logs del servidor, no sólo en la consola. Un reporte CSP no demuestra que el ataque se haya ejecutado. No registrar tokens, cookies, cuerpos documentales o URLs de capacidad. Repetir en navegadores soportados y perfiles independientes; los resultados no se generalizan a otros despliegues.
