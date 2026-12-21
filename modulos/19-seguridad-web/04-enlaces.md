# 19.04 — Navegación segura, redirecciones y validación de destinos

[Índice](README.md) · [Laboratorio 04](laboratorios/L04-enlaces.md) · [Código](codigo/enlaces.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

Las URLs no son simples strings. El navegador y bibliotecas del servidor analizan componentes como esquema, autoridad, host, puerto, ruta, query y fragment. El significado de un texto depende de si se resuelve como URL relativa, base del documento o URL absoluta; por ejemplo un redireccionamiento interno después de login no debería aceptar cualquier destino proporcionado por el usuario. Un redirect abierto puede sacar al usuario del contexto esperado y afectar flujos de autenticación, consentimiento, descarga e invitación. No introducir instrucciones de explotación; el mecanismo a comprobar es que la aplicación permite sólo destinos legítimos y no deriva estructura a partir de texto arbitrario.

Para un flujo de retorno (p.ej. abrir documentos tras login), preferir un identificador de navegación, "documentos", que el servidor transforma a ruta fija. Evitar aceptar URL libre incluso si se pretende que sea interna. Si negocio exige enlaces externos, aplicar un contrato por caso: esquemas autorizados, destino de confianza, parser apropiado, política de origen exacta, permiso asociado, sin credenciales ni parámetros sensibles. Validar después de resolver relative URL respecto de base conocida y usar el resultado validado. No confiar en startswith de host, expresiones regulares parciales o simple sustitución de caracteres. La validación realizada por un parser debe corresponder al componente que usará el valor; normalizaciones diferentes pueden introducir discrepancias.

En el fixture, destino("documentos") retorna /portal/documentos, destino("ayuda") retorna /portal/ayuda, y otros valores no se admiten. No usa URL como entrada de navegación. Es más limitado que una validación de URLs genérica, precisamente la ventaja didáctica: la aplicación controla completamente la gramática. Para deep links, puede haber rutas templadas con identificadores tipados y verificación de permiso posterior. El router sólo resuelve una ruta, no autoriza el recurso. Los enlaces de firma requieren su propio alcance, expiración, usuario y política de uso; se estudian en 18/19, no mezclar redirect con token.

En un frontend, base-uri de CSP puede limitar cambios de base del documento; un enlace con target nuevo merece revisar rel=noopener y política de referrer según el caso. Evitar incluir credenciales o capacidades en query de URLs que aparecen en logs, historial o referrers. Los estados de autenticación modernos exigen coincidencia exacta de callbacks autorizados y protección del flujo (módulo 20). No introducir un redirect genérico para evitar registrar destinos permitidos.

**Ejercicio:** compara el mapa de navegación interno con una necesidad real de compartir archivo. ¿Qué valores están en el contrato? ¿Quién elige la ruta? ¿Dónde se vuelve a autorizar el objeto? Una prueba positiva confirma rutas predefinidas; negativa opción "otro" debe rechazar, sin iniciar ninguna navegación.

## Referencias

R327, R329, R333; consultar [fuentes primarias](../../docs/referencias.md).
