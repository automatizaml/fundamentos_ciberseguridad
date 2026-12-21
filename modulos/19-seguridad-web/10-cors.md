# 19.10 — CORS: preflight, credenciales, cache y límites de autorización

[Índice](README.md) · [Laboratorio 10](laboratorios/L10-cors.md) · [Código](codigo/cors.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

CORS es un protocolo entre navegador y servidor para autorizar la lectura de determinadas respuestas cross-origin desde código cliente. En algunas solicitudes, el navegador realiza antes una petición OPTIONS de preflight indicando origen, método futuro y headers solicitados. El servidor responde con política aplicable. El navegador, no la API por sí sola, decide si continuar y compartir respuesta. Una petición que no requiere preflight aún puede llegar al servidor; por eso CORS no evita CSRF ni autoriza acciones. Clientes no navegador no están sujetos al mismo enforcement. Configurar CORS no equivale a proteger recursos internos de usuarios sin permiso.

Access-Control-Allow-Origin puede expresar origen concreto o wildcard según diseño. Cuando se requieren credenciales, no utilizar wildcard como origen permitido; el intercambio debe respetar las reglas de credenciales del navegador y lista exacta. Access-Control-Allow-Methods y Allow-Headers describen métodos/headers admitidos en contexto de CORS, no reemplazan routing ni ACL. Expose-Headers permite que el código lea determinadas cabeceras de respuesta. Vary: Origin ayuda a caches a separar respuestas que dependen del origen; si la respuesta preflight cambia según método o headers y se cachea, separar dimensiones pertinentes. Cache-Control y Access-Control-Max-Age tienen propósitos diferentes; revisar política de privacidad y duración de preflight. Un origen autorizado para leer un recurso no significa que el usuario de ese origen esté autenticado.

El caso de aula permite exactamente portal.lab.test, GET/POST y Content-Type/X-CSRF-Token. La variante ASGI admite además header de actor ficticio exclusivamente de prueba. Ninguna API productiva debe confiar en un header de identidad directamente proporcionado por cliente. El modelo cors.py retorna diccionario vacío al rechazar origen, método o header. El middleware Starlette real en el taller responde a OPTIONS permitida con status 200 y origen correspondiente, y a la no permitida con 400 y sin ACAO de ese origen. Esos resultados son de servidor ASGI, no de navegador. La URL portal se usa como origen en la operación mutadora same-origin; las pruebas OPTIONS apuntan al host ficticio API en el mismo transporte interno, para aislar el comportamiento de middleware. La política de mutación sigue siendo más restrictiva; que preflight pase no implica que un POST cross-origin vaya a ser admitido.

```mermaid
sequenceDiagram
 participant C as Cliente navegador conceptual
 participant S as API
 C->>S: OPTIONS (origen, método, headers)
 S-->>C: Política CORS
 Note over C,S: El navegador decide si permite la solicitud/lectura
 C->>S: POST con identidad, token y datos
 S->>S: Validación de intención, ACL y estado
 S-->>C: Resultado acotado
```

En producción, probar respuestas de error y preflight, cabeceras efectivas de proxy, caches y autenticación con navegador propio. Evitar reflejar cualquier Origin de entrada; no usar CORS como única protección de una API. Diferenciar necesidad de CORS para frontend separado de diseño BFF mismo origen, que puede reducir superficie pero exige autoridad de proxy.

## Referencias

R327, R342, R343; consultar [fuentes primarias](../../docs/referencias.md).
