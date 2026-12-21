# Anexo E — 50 recetas de diagnóstico

[Índice](../README.md)

Aplicar únicamente a fixtures o staging propio autorizado. Cada receta describe hipótesis, observación y criterio de salida; no reemplaza un procedimiento de cambios. Reproducir el fallo con caso sintético, conservar estado antes/después y repetir prueba positiva después de corregir. Si no se dispone del componente real, registrar NO_EJECUTADO.

| N.º / Síntoma | Área | Siguiente comprobación | Evidencia de salida |
|---|---|---|---|
| 1. Texto desaparece o cambia | HTML | Comparar texto esperado con tokens y DOM de aula; escape una sola vez. | Texto fiel sin nodos adicionales. |
| 2. Etiqueta inesperada | HTML | Revisar contexto de interpolación; reemplazar HTML dinámico por texto o bloques tipados. | Árbol contiene únicamente nodos previstos. |
| 3. URL incorrecta | Navegación | Comparar URL normalizada con origen y tabla de destinos aprobados. | Únicamente destino autorizado. |
| 4. Documento rico mal renderizado | RAG / UI | Validar esquema de bloque y límites antes de renderizar; no recuperar HTML arbitrario. | Bloques fuera de esquema rechazados. |
| 5. Recurso propio bloqueado | CSP | Correlacionar directiva efectiva y tipo de recurso; corregir origen o flujo de build. | Recurso legítimo funciona sin relajar toda la política. |
| 6. Política parece inactiva | CSP | Revisar header del documento y distinguir report-only. | Política de enforcement observada en navegador. |
| 7. Nonce repetido | CSP | Comparar respuestas propias y revisar generación por solicitud y caché. | Nonce fresco para cada documento aplicable. |
| 8. Sesión no persiste | Cookie | Revisar ámbito, Secure, expiración y sitio del flujo. | Cookie emitida y aplicada sólo al ámbito previsto. |
| 9. Cookie demasiado amplia | Cookie | Inventariar nombres y Domain/Path; preferir host propio con arquitectura adecuada. | Subsistemas no reciben cookie innecesaria. |
| 10. 401 y 403 confundidos | API | Identificar autenticación frente a autorización; comprobar estado final. | Respuesta y efecto se ajustan a contrato documentado. |
| 11. PUT parcial no esperado | HTTP | Revisar semántica, DTO y autorización de transición. | Método y cambio exacto definidos. |
| 12. CSRF ausente | CSRF | Revisar vínculo token-sesión, origen y validación server-side. | Caso sin token denegado y estado intacto. |
| 13. Token de otra sesión | CSRF | Comprobar comparación con contexto real de sesión. | Rechazo aunque token tenga forma válida. |
| 14. Origin ausente | CSRF | Definir qué clientes pueden omitirlo; proteger escritura por token y política. | No hay aceptación implícita de origen desconocido. |
| 15. CORS bloquea cliente legítimo | CORS | Revisar esquema, host, puerto, método, headers y preflight. | Origen específico autorizado, no wildcard improvisado. |
| 16. Preflight funciona pero acción falla | CORS | Leer por separado OPTIONS, auth y autorización de operación. | OPTIONS no concede autoridad. |
| 17. Cache mezcla orígenes | CORS | Revisar Vary: Origin cuando respuesta es variable. | Respuesta de origen correcto y cache privado según contexto. |
| 18. Egreso sin dueño | SSRF | Asignar integración identificada y destino persistido administrativamente. | Sin URL arbitraria del cliente en transporte. |
| 19. Destino cambia de dirección | SSRF | Verificar resolución y conexión efectivas en staging aislado con política de red. | Cada conexión queda dentro de autoridad autorizada. |
| 20. Redirección no prevista | SSRF | Revisar configuración de transporte; denegar salto o reautorizar completo. | Ninguna conexión fuera de política. |
| 21. Cliente retiene respuesta grande | Egreso | Acotar bytes leídos, tiempo total y liberación de recursos. | Cierre al superar presupuesto. |
| 22. HTTP remoto devuelve tipo inesperado | Egreso | Controlar status, tipo y parser; tratar metadatos como no confiables. | Respuesta incompatible no se procesa. |
| 23. Credenciales llegan a integración incorrecta | Egreso | Separar clientes y credenciales por identidad de destino. | No se reenvían cabeceras de sesión general. |
| 24. Multipart excesivo | Carga | Aplicar límites antes del parser y durante streaming. | Rechazo sin archivo publicado ni consumo no acotado. |
| 25. MIME declarado no coincide | Carga | Revisar firma real y parser permitido; no confiar en extensión. | CUARENTENA o RECHAZADO. |
| 26. Nombre de archivo extraño | Almacenamiento | Separar display name, identificador y ruta generada. | Ninguna ruta se deriva del nombre recibido. |
| 27. Archivo público por error | Almacenamiento | Revisar configuración de volumen y ruta servida; separar cuarentena. | Sin acceso directo desde web ni lectura de otros tenants. |
| 28. Digest no coincide | Cuarentena | Comparar identidad de bytes antes de mover y después de recibir análisis. | No se promueve objeto diferente. |
| 29. ZIP contiene miembros inesperados | ZIP | Inspeccionar metadatos y presupuestos sin extracción. | Archivo incompatible rechazado. |
| 30. ZIP supera cuota al leer | ZIP | Acotar volumen expandido real además del declarado. | Detención segura, sin publicar archivos parciales. |
| 31. Motor de análisis no responde | Cuarentena | Mantener estado pendiente; revisar trazabilidad e idempotencia de trabajo. | Sin promoción por timeout. |
| 32. Dictamen obsoleto | Cuarentena | Asociar motor, versión, fecha, bytes y política de reanálisis. | Sólo se promueve evidencia vigente. |
| 33. Descarga de otro tenant | Autorización | Verificar sujeto, tenant, ACL, propiedad, rol y consulta. | Rechazo sin bytes ni metadatos. |
| 34. Propietario no tiene privilegio de firma | Autorización | Separar permisos por acción y estado, no sólo propietario. | Transición no autorizada denegada. |
| 35. Cliente envía propiedad adicional | DTO | Revisar modelo de entrada con allowlist explícita. | Error antes de actualizar persistencia. |
| 36. JSON ambiguo | DTO | Verificar claves duplicadas en parser y tamaño máximo. | Rechazo sin cambio. |
| 37. Endpoint devuelve más campos | DTO | Verificar proyección de respuesta por función y sujeto. | No hay atributos internos innecesarios. |
| 38. Nombre de descarga no seguro | Descarga | Usar nombre generado y Content-Disposition documentado. | Sin ruta ni controles de header. |
| 39. Se abre contenido activo en portal | Vista previa | Separar origen y parser, decidir attachment o representación derivada. | No comparte autoridad del portal. |
| 40. Archivo revocado sigue disponible | Cache | Revisar TTL, invalidación y autorización por solicitud; comprobar estado. | Revocación coherente con contrato. |
| 41. Capacidad se reutiliza | Enlace temporal | Revisar consumo atómico y alcance del token. | Segundo consumo denegado si contrato es de uso único. |
| 42. Token en log | Auditoría | Redactar cabeceras y URL antes de persistir evento. | Logs correlacionables sin secretos. |
| 43. Ventana recibe evento inesperado | postMessage | Comprobar origen, fuente y schema; efecto de mensaje separado de autenticación. | Mensaje no permitido sin cambio. |
| 44. Frame se renderiza fuera de contexto | Clickjacking | Revisar frame-ancestors y política de embedding. | Sólo integraciones aprobadas. |
| 45. Cola crece por documentos | Disponibilidad | Medir tamaño, concurrencia, prioridad y expiración por tenant. | Presupuesto por tenant y recursos recuperables. |
| 46. RAG sugiere una acción no permitida | IA | Revisar autoridad del conector y validar servidor, no prompt. | Propuesta no altera permiso. |
| 47. Registro atribuye acción a usuario falso | Auditoría | Separar actor autenticado de campos de formulario. | Evento proviene de contexto autenticado. |
| 48. Prueba HTTP pasa pero navegador falla | ASGI | Comparar alcance de suite ASGI con N01–N22. | Resultado de browser permanece pendiente hasta observarlo. |
| 49. Deploy no reproduce regresión | DevSecOps | Identificar commit, runtime, rutas y config desplegados. | Evidencia vinculada a versión exacta. |
| 50. Control se declara completo por modelo | Gate | Separar pasa local, modelo, no ejecutado y prueba real. | Gate pendiente mientras falte evidencia obligatoria. |
