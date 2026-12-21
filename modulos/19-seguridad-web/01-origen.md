# 19.01 — Modelo de seguridad del navegador: origen, sitio y fronteras

[Índice](README.md) · [Laboratorio 01](laboratorios/L01-origen.md) · [Código](codigo/origen.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

## El navegador como ejecutor y mediador

Una aplicación web no es sólo una API y una base. El navegador recibe bytes, interpreta formatos, crea un árbol DOM, ejecuta scripts, gestiona cookies, realiza navegaciones y comparte datos bajo reglas de origen. Una respuesta HTTP válida puede ser interpretada de distinta manera según Content-Type, contexto de inserción, política del documento y comportamiento del cliente. La seguridad debe diseñarse para cada transición: datos de usuario hacia HTML, HTML hacia DOM, JavaScript hacia una API, petición hacia operación, archivo hacia parser y backend hacia otro servicio.

Un origen es la combinación esquema/host/puerto. El concepto de sitio usado por cookies SameSite y Fetch Metadata suele basarse en esquema y dominio registrable, no en puerto. Las subaplicaciones de una organización pueden ser mismo sitio y distinto origen. Dos páginas de distinto origen no se convierten en una sola por compartir certificado o pertenecer a la misma empresa. Algunos documentos tienen origen opaco, como ciertos documentos sandboxed; no tratar el valor textual null como permiso universal.

| Cambio | Origen | Consecuencia de diseño |
|---|---|---|
| portal.lab.test a api.lab.test | Distinto | Revisar CORS y autoridad backend |
| puerto 443 a 8443 del portal | Distinto | Same-origin no depende sólo de host |
| mismo origen, rutas diferentes | Igual | La ruta no crea una frontera DOM/cookie fiable |
| mismo sitio, subdominio distinto | Puede ser distinto origen | SameSite no sustituye origen ni CSRF |

El Same-Origin Policy restringe muchas lecturas entre orígenes, pero no impide todos los envíos ni todas las cargas. Una navegación, ciertas formas o recursos embebidos pueden generar solicitudes. El servidor sigue siendo responsable de autenticar y autorizar la acción. CORS regula cuándo el navegador permite compartir una respuesta con el script; no es autenticación, firewall ni control de autorización para clientes no navegador. CSRF aprovecha diferencias entre enviar una petición y leer su respuesta; XSS afecta interpretación de datos dentro del contexto de una aplicación. SSRF es otra frontera, porque quien realiza una solicitud es el servidor.

```mermaid
flowchart LR
 A[Dato no confiable] --> B[Cliente DOM y navegador]
 B --> C[API: identidad, intención, recurso]
 C --> D[(Datos multitenant)]
 C --> E[Adaptador de egreso limitado]
 C --> F[Almacén de archivos]
```

Los programas usan dominios reservados de aula lab.test, sin resolución DNS. origen.py representa tres valores exactos previamente elegidos; no pretende implementar un canonicalizador URL general ni Public Suffix List. En el laboratorio se compara igual, host distinto y puerto distinto; Node prueba URL.origin sobre los mismos valores. Para una aplicación real, determinar origen público esperado con configuración de confianza del proxy, no aceptar Host/X-Forwarded-* del cliente sin validar la cadena (módulo 17).

**Ejercicio de arquitectura:** dibuja los orígenes de frontend, API, visor documental y almacenamiento de tu SaaS, sin usar sus direcciones reales. Identifica el contexto de cookies y la autoridad de cada servidor. ¿Qué pasaría si el visor compartiera origen con la aplicación principal?

## Referencias

R326, R327, R328; consultar [fuentes primarias](../../docs/referencias.md).
