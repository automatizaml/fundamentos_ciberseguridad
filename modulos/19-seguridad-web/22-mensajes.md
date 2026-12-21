# 19.22 — postMessage, iframes y comunicación entre ventanas

[Índice](README.md) · [Laboratorio 22](laboratorios/L22-mensajes.md) · [Código](codigo/mensajes.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

Una aplicación puede integrar un visor o una herramienta de otro origen dentro de un iframe o abrir una ventana de autorización. La comunicación entre documentos puede requerir postMessage. La plataforma ofrece un canal para enviar datos entre ventanas, pero la aplicación debe decidir de quién acepta mensajes y cuál es su efecto. No aceptar una acción porque una estructura de mensaje contiene un campo "usuario", ni usar el origen del remitente como permiso de recurso. Un mensaje que representa "visor listo" no debería ejecutar una firma, cambiar ACL o elegir una URL. 

En emisor, targetOrigin debe ser origen exacto esperado cuando es posible y no enviar secretos a destinos no verificados. Un iframe puede navegar después de creado, por lo tanto no basta con recordar su URL inicial; el receptor debe comprobar event.origin, referencia event.source comparada con ventana esperada, esquema de datos y estado del intercambio. Para origen opaco, el valor de origin puede ser null; no conceder autoridad por esa coincidencia. Validar tipos, cardinalidad, métodos y finalidad. Mensaje de datos no significa que deba interpretarse como HTML, ejecutar JavaScript ni acceder a recursos. Usar una acción de negocio definida, no una estructura de instrucciones.

En una integración crítica, vincular mensajes a una sesión/operación lógica con nonce o correlación confiable cuando corresponda, protocolo de handshake, expiración, estado esperado, confirmación y cierre; no sustituye verificación de origin/source y ACL. Si se recibe un mensaje después de revocación, volver a validar estado de objeto. El valor event.origin es el origen del momento de envío conforme a la plataforma, no identidad permanente de ventana. Los datos se transfieren mediante structured clone según API; tratar objetos como no confiables y definir schema. Para visor aislado, revisar atributos sandbox, permisos, navegación superior, scripts y cookies; sólo conceder capacidades necesarias. Si mismo origen no es necesario, separar orígenes y no compartir cookies/sesión.

mensajes.py modela receptor "visor-listo": origen fijo visor.lab.test, fuente debe ser exactamente el objeto esperado, mensaje tiene tipo e id entero de 1–99. Retorna copia de evento validado, no hace petición ni altera DB. Otro origen, fuente diferente, propiedad extra y bool se rechazan. El objeto de Python no equivale a WindowProxy, ni evento de navegador real. El ejemplo Node trabaja con setter de texto, no postMessage real. Una prueba de integración navegador propia debe lanzar dos orígenes propios controlados, verificar navegación y eventos de mensajes permitidos/denegados, evitar páginas externas y guardar sólo resultado categórico. En esta edición no hay binario de navegador funcional, por lo que queda pendiente.

**Práctica de diseño:** describe visor de PDF que sólo comunica "listo", número de página acotado y error categórico. ¿Qué información no debe pasar al iframe? ¿Quién puede iniciar descarga o firma? ¿Qué sucede si cambia el documento que se está visualizando?

## Referencias

R367, R368, R357; consultar [fuentes primarias](../../docs/referencias.md).
