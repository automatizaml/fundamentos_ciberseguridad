# F — Recetas de diagnóstico y reconciliación

[Volver al módulo](../README.md)

Cada receta parte de información ya suministrada sobre un recurso preidentificado de un laboratorio propio. No busca destinos nuevos. Registra origen, hora, alcance, identificador, incertidumbre y responsable. Las verificaciones son locales sobre fixtures.

| Síntoma | Pregunta técnica | Evidencia / práctica | Decisión prudente |
|---|---|---|---|
| Dos VMs con igual IP | ¿Proveedor/cuenta/región/ID coinciden? | A: claves y colisiones | Separar hasta reconciliar |
| IP cambió | ¿Cambió identidad o atributo? | A: replace de IP | Conservar historial de alias |
| Dos fuentes difieren | ¿Tienen igual corte y significado? | B: conflicto E1/E2 | No elegir por mayoría |
| Ficha antigua | ¿Sigue en ventana de frescura? | B: corte +2 h | Estado vencido, pedir evidencia |
| Sin fila de inventario | ¿Falta cobertura? | B: sin observación | No declarar inexistencia |
| Bind 0.0.0.0 | ¿Qué namespace y familia? | C: caso wildcard | Separar bind de alcance |
| Bind :: | ¿V6ONLY observado? | C: tres variantes | Indeterminado para IPv4 si falta dato |
| Mismo puerto, distinta familia | ¿Hay dual-stack efectivo? | C: IPv4/v6 | No sumar ni fusionar ciegamente |
| TCP y UDP mismo número | ¿Cuál protocolo? | D: socket propio | Clasificar por transporte |
| Proceso activo, sin escucha | ¿Servicio no es servidor? | E: activo sin escucha | Precisar rol y corte |
| Servicio inactivo | ¿Hay socket de activación? | E: fixture de socket | No asumir deshabilitación |
| AAAA expirado | ¿TTL vigente de familia AAAA? | F: t=30 | No inferir ausencia real |
| CNAME circular | ¿Cadena del fixture es consistente? | F: test_ciclo | Reportar error de modelo |
| Publicación sin IP | ¿Cuál es default efectivo? | G: bind default | No inferir loopback |
| Puerto interno distinto al host | ¿Se registraron ambos? | G: publicación | Mantener campos separados |
| Publicación con modo routed | ¿Aplica el modelo NAT? | G: modo fuera | Documentar que el modelo no aplica |
| SG permite y ACL deniega | ¿Son capas necesarias distintas? | H/I: modelos de reglas | Aislar componente y dirección |
| Permite L4, aplicación deniega | ¿La decisión es de transporte o recurso? | H: aplicación separada | No inferir autorización |
| Ruta de proxy sin destino | ¿Upstream inventariado? | J: servicio ausente | Conciliar catálogo |
| SAN no contiene nombre | ¿Se trata de nombre exacto? | K: metadata | No certificar confianza |
| Permiso aparentemente ausente | ¿Cobertura IAM completa? | L: ausencia None | Diferenciar desconocido |
| Imagen solo tiene tag | ¿Existe evidencia inmutable? | M: digest | Registrar referencia y digest observado |
| Base afectada por cambio | ¿Quién consume dependencia declarada? | N: consumidores | Coordinar continuidad |
| Servicio desaparece entre snapshots | ¿Activo cubierto en la segunda revisión? | O: actual desconocido | No declarar retiro |
| Cobertura mejora por reducir universo | ¿Mismo denominador? | P: universo | Publicar ambos cortes |
| Excepción vence al corte | ¿Hay aprobación vigente? | P: vence exactamente | Renovar control o revisar excepción |
| Integrador devuelve desconocido | ¿Qué evidencia necesaria falta? | Q: perímetro vencido | No declarar exposición ni cierre |
