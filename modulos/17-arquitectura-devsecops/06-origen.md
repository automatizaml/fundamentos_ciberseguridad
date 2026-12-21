# 17.06 — Arquitectura del navegador: origen, CORS y límites de confianza

[Índice](README.md) · [Laboratorio F](laboratorios/F-origen.md)

**Objetivo:** distinguir origen web, autorización y mecanismo de acceso de scripts del navegador.

El origen de una URL HTTP(S) se determina por esquema, host y puerto efectivo. Dos rutas distintas pueden tener el mismo origen; HTTP y HTTPS del mismo host no, y el puerto importa. Same-origin policy limita interacciones entre orígenes desde el navegador; los detalles dependen del tipo de recurso y operación. La separación de orígenes no sustituye la autenticación ni el control de recursos del servidor. Un cliente fuera del navegador no hace cumplir CORS.

| Comparación con https://app.lab.test | Mismo origen |
|---|---|
| https://app.lab.test:443 | sí |
| http://app.lab.test | no |
| https://app.lab.test:444 | no |
| https://api.lab.test | no |

origen.py interpreta exclusivamente orígenes de aula con hosts ASCII .test, sin ruta, usuario, fragmento o query, y normaliza puertos por defecto. No pretende implementar el algoritmo WHATWG completo, orígenes opacos, IPv6 o IDNA. La comparación exacta de tuplas evita confundir prefijos del texto con identidad. La lista de orígenes permitidos tiene una entrada; cors decide sobre método y cabeceras de aula. No realiza peticiones ni implementa un middleware CORS completo.

## Modelo de petición cross-origin

```mermaid
sequenceDiagram
    participant B as Navegador
    participant A as API
    B->>A: preflight si corresponde
    A-->>B: política CORS
    B->>A: solicitud de recurso autorizable
    A->>A: identidad y autorización
    A-->>B: respuesta + cabeceras
    B->>B: aplica política de lectura
```

Una solicitud no simple puede generar preflight OPTIONS. El navegador comprueba métodos y cabeceras autorizados y aplicabilidad de credenciales. Las solicitudes simples no dependen siempre de preflight; una respuesta inaccesible para script no implica que el servidor no haya procesado la operación. Por eso validar únicamente Origin o CORS es insuficiente para evitar CSRF y no prueba autorización.

Nuestro modelo emite un Access-Control-Allow-Origin exacto y Vary: Origin; si la decisión permite credenciales, añade Access-Control-Allow-Credentials: true. En una implementación real se requiere aplicar correctamente las cabeceras a todas las respuestas pertinentes, preflight y cachés, no usar comodines con credenciales y revisar cómo se gestionan cookies. Cookies usan conceptos de site y atributos (que no coinciden exactamente con origen); se estudiarán en módulos 19–20. El modelo no autentica, no establece cookies y no da acceso a datos.

El caso de frontend y API bajo un mismo origen a través del gateway reduce parte de la complejidad de CORS, no la necesidad de autorización, protección de sesión o validación de cabeceras. Una arquitectura multi-origen también puede ser válida si la política se modela y prueba.

**Actividad:** predice decisión para esquema distinto, puerto distinto, método no permitido y el origen permitido. Justifica por qué una operación permitida por la función CORS sigue necesitando permiso de recurso. Referencias R278, R279, R265.
