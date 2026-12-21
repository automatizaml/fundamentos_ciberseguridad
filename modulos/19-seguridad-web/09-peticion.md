# 19.09 — Métodos HTTP, Origin, Fetch Metadata y control de petición mutadora

[Índice](README.md) · [Laboratorio 09](laboratorios/L09-peticion.md) · [Código](codigo/peticion.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

La semántica HTTP es parte de la seguridad. GET y HEAD se diseñan como métodos seguros respecto de cambios de estado solicitados; ello no significa que no puedan registrar métricas o logs. Una ruta de aprobación, borrado o cambio de configuración no debe realizar su efecto mediante GET, pues navegaciones, precargas y caches pueden activar solicitudes sin la intención esperada. POST/PATCH/PUT/DELETE definen operaciones diferentes; idempotencia no equivale a autenticación ni a seguridad de método. Método declarado debe coincidir con lógica que decide el servidor; no aceptar overrides genéricos sin contrato.

Para una operación mutadora en un portal con sesión, combinar una política de origen esperado, token válido, método, tipo de contenido y decisión de autorización. Origin describe origen de ciertos contextos de solicitud; puede faltar en escenarios legítimos o tener valor opaco. El servicio decide qué casos acepta, con política conservadora y caminos separados para integraciones no navegador. No construir origen objetivo desde cabeceras de cliente sin frontera de proxy de confianza. Referer puede aportar señal alternativa según privacidad y ausencia; nunca tratar su ausencia como autorización automática. Fetch Metadata entrega señales como Sec-Fetch-Site, Mode, Dest y User; permiten definir política de contexto, no reemplazan autorización y pueden no estar presentes en algunos clientes. Un cliente no navegador puede enviar cabeceras que parezcan legítimas, por lo que estos controles son complementarios.

El contrato peticion.py sólo acepta POST, Origin exacto portal, Fetch-Site same-origin o ausencia (en este caso con Origin y token obligatorio), Content-Type exactamente application/json y token válido. Es intencionalmente conservador: no acepta parámetros MIME ni otros tipos, aunque en aplicaciones reales puede haber un parser de media types que admita parámetros válidos. No copiar esa igualdad textual como parser MIME universal. Política para clientes modernos puede exigir Fetch Metadata cuando corresponda y tratamiento definido de ausencia. La lógica de negocio debe ejecutar después de validación; un rechazo debe conservar estado.

En FastAPI, los controles pueden ocurrir en middleware o dependencias, pero autorización de recurso requiere datos específicos de ruta/operación y contexto. Evitar que una ruta alternativa, alias o método de exportación eluda controles. No asumir que validar token en frontend basta. Si CORS preflight se permite, todavía se comprueba token y permiso en petición real. Los errores de contrato deben mapearse a respuestas acotadas; no devolver detalles de token, sesión o ACL.

El laboratorio ejecuta matriz método×origen×token×Fetch-Site; se verifica tanto rechazo como caso permitido. La app ASGI utiliza exactamente esta función antes de cambiar estado. Origin/Fetch-Site se suministran como headers de prueba: sólo se prueba decisión del servidor, no que un navegador los genere de cierta forma.

## Referencias

R339, R340, R341; consultar [fuentes primarias](../../docs/referencias.md).
