# 17.07 — Reverse proxy, identidad del borde y reescritura de rutas

[Índice](README.md) · [Laboratorio G](laboratorios/G-proxy.md)

**Objetivo:** separar información de transporte, cabeceras recibidas y contexto que la aplicación puede confiar.

En un stack Nginx → FastAPI, el borde puede terminar TLS, recibir el Host público, aplicar límites y reenviar a una API privada. El backend puede observar una conexión distinta y una dirección del borde en vez de la del navegador. Para construir URLs públicas o redirects necesita contexto del esquema, host y prefijo visto desde fuera. Si confía en valores que aparecen en cualquier solicitud, mezcla afirmaciones de cliente con observaciones del proxy. El problema está en la procedencia, no en el nombre de la cabecera.

El diseño debe establecer qué componente conoce el destino público, cuál observa la identidad de transporte, dónde se normalizan y sobrescriben metadatos reenviados, y qué pares están autorizados a llegar al backend. Configurar servidores para confiar solamente en peers efectivamente autorizados; revisar el comportamiento exacto de versiones del proxy y servidor (R281–R282). No aceptar un conjunto ilimitado de proxies por conveniencia sin un perímetro probado. El cliente no debe poder acceder directamente a un puerto backend que espera contexto del borde. Verificar rutas, redirects, URL absoluta, logs y límite de red, cada uno con evidencias separadas.

## Modelo del salto

Salto tiene peer, scheme, host y prefijo. peer representa una identidad previamente comprobada, no un campo de HTTP que el solicitante seleccione. El único salto de aula permitido es edge-lab, https://app.lab.test y prefijo /portal. url_publica solo construye dos rutas fijas. Un salto directo o host distinto devuelve None. No abre conexiones ni reenvía tráfico.

El término root_path describe la ubicación lógica de una aplicación si un proxy elimina prefijo; no es un filtro de acceso ni identidad. Si el gateway recibe /portal/inicio y la API recibe /inicio, el backend aún debe conocer que su URL pública contiene /portal. Distinguir la transformación de ruta usada para routing de la fuente de identidad del usuario. No confiar en que las rutas no visibles en la UI no existan; los permisos se verifican al ejecutar funciones.

## Fronteras de transporte

TLS puede finalizar en borde y comenzar un nuevo canal hacia el backend. Cifrar navegador→borde no demuestra cifrado de borde→API; el DFD contiene flujos separados. Revisar identidad y validación de certificado de cada salto si TLS es requisito. El laboratorio no levanta Nginx o FastAPI reales ni controla interfaces. El módulo 11 probó TLS local y 08 un proxy acotado; aquí se explicita la semántica de arquitectura, no se crea un proxy configurable.

**Actividad:** dibuja el caso de API y BFF con prefijos distintos. Indica cuál tiene capacidad de construir URL pública y cómo se probaría que un peer no autorizado no puede declarar metadatos confiables. Referencias R265, R281, R282.
