# 14. SNI, ALPN, HTTP y reverse proxy

Un servidor moderno puede alojar múltiples nombres virtuales en una sola dirección y puerto. TLS empieza antes de HTTP, por lo que todavía no hay Host ni ruta HTTP al seleccionar una credencial. SNI (RFC 6066) permite que ClientHello indique server_name; ALPN (RFC 7301) negocia protocolo de aplicación dentro del handshake. Ambos no sustituyen verificación de identidad.

## SNI: selección de contexto

El cliente manda portal.test en la extensión server_name, con tipo host_name y longitud. El servidor puede seleccionar contexto TLS que contenga certificado, claves y política correspondiente al nombre. Una implementación puede usar un contexto por defecto si falta SNI o rechazar nombres no previstos, según política. El nombre no debe ser una IP literal como host_name en este perfil. En el laboratorio, callback registra nombre y rechaza inesperados; no realiza búsqueda de certificados por entrada arbitraria ni lee archivos.

Después, el cliente valida el SAN del certificado elegido contra referencia local. Un servidor con dos nombres pero sin certificado compatible para uno puede presentar default y generar error de hostname. Un cliente que omite SNI no equivale a cliente que omite validación de nombre; se pueden configurar ambas cosas separadamente. SNI visible en ClientHello convencional puede revelar destino lógico a observadores incluso si los datos HTTP se cifran; ECH depende de soporte y configuración, no se ha ejercitado.

## ALPN: selección de sintaxis posterior

ALPN lleva una lista de IDs opacos con longitud: http/1.1, h2, por ejemplo. La elección es un solo valor de la intersección aceptado por servidor según protocolo y configuración. El cliente no debe asumir h2 simplemente por ser TLS 1.3. Un servidor puede rechazar falta de intersección o negociar ningún ALPN según pila/aplicación. Si la biblioteca SSL selecciona h2, aún se requiere hablar HTTP/2 correctamente, incluyendo preface y frames; imprimir h2 no los implementa. HTTP/3 usa h3 sobre QUIC, no sobre socket TLS/TCP del laboratorio.

| Cliente ofrece | Servidor configurado | Observación del laboratorio |
|---|---|---|
| http/1.1 | h2, http/1.1 | http/1.1 |
| http/1.1, h2 | h2, http/1.1 | h2 (preferencia de servidor en pila probada) |
| protocolo desconocido | h2, http/1.1 | None en pila probada |
| Nombre inesperado | callback de política | Rechazo |

El parser local ClientHello muestra lista ALPN y SNI real capturados desde memoria. El HTTPS local implementa una respuesta HTTP/1.1 sencilla, no h2. Sería incorrecto pasar texto HTTP/1.1 sobre una conexión cuya aplicación está acordada como h2. El servidor de HTTP/1.1 de la práctica solo declara dicho protocolo. La política puede fallar antes de aplicación si se requiere ALPN específico.

## HTTP Host y separación de recursos

Supón dos nombres para el mismo proxy 127.0.0.1 virtual. Un cliente establece TLS para portal.test, luego envía Host: api.test. El proxy debe definir reglas de autoridad y enrutamiento, no aceptar toda combinación de SNI/Host. En HTTP/2 se usa :authority; ciertos clientes pueden reutilizar conexiones bajo condiciones específicas de autenticación y autoridad, por lo que una política universal «siempre SNI=Host» no describe toda semántica HTTP. Define qué nombres y autoridades correspondan en tu despliegue, valida la autoridad y no confíes en encabezados de reenviado recibidos de clientes. El certificado del edge protege un enlace, no la identidad automática de upstream.

Caso realista de diseño: Nginx recibe firma.example.test y rag.example.test, termina TLS externo y encamina internamente a servicios distintos. Verifica TLS del upstream por su nombre lógico (por ejemplo api-interna.test) y CA adecuada aunque TCP destine a IP privada. Las identidades del enlace edge y backend son distintas. El header Host que use la aplicación se define según contrato de enrutamiento, no se copia sin límites.

## Práctica y diagnóstico

[Laboratorio L](laboratorios/L-sni-alpn.md) ejecuta callback y negociación real en MemoryBIO; [H](laboratorios/H-clienthello.md) inspecciona extensiones y [O](laboratorios/O-https.md) comprueba petición HTTP local. Registra el nombre del cliente solicitado y el valor ALPN en ambos extremos. Cambia únicamente oferta ALPN a http/1.1 y a un valor desconocido; compara. Configurar una selección de contexto por nombre constituye otro ejercicio de diseño, no se modifica Nginx real. El propósito es separar tres decisiones: alcanzar endpoint, autenticar servicio y enviar mensaje según protocolo de aplicación.

Siguiente: [operación y diagnóstico](15-operacion-diagnostico.md).
