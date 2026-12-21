# 17.08 — SSR, BFF, frontend y proyección mínima de datos

[Índice](README.md) · [Laboratorio H](laboratorios/H-proyeccion.md)

**Objetivo:** entender qué datos de servidor pasan al cliente, incluso sin mostrarse visualmente.

En una arquitectura híbrida como Next.js, Server Components y lógica de servidor permiten tratar información sin enviar toda la lógica al navegador. El límite relevante es la serialización de datos, no solo dónde se escribió un archivo. Si un objeto cruzó al cliente en props, HTML, payload de hidratación, respuesta API o un resultado serializado, ocultar una columna no elimina el dato recibido. La estrategia de seguridad de datos recomienda puntos de acceso y proyecciones explícitos; verificar el comportamiento con la versión y modo de renderizado concreto (R280).

El BFF puede concentrar llamadas a servicios, adaptar DTOs y gestionar sesión; no debe ser la única frontera si la API mantiene operaciones accesibles desde otras aplicaciones. Cada servicio que ejecuta una operación debe verificar autorización en su contexto. La decisión de añadir BFF depende de requisitos, latencia, complejidad y consumidores, no de una receta universal.

## DTOs y rastreo de salida

proyeccion.py mantiene un registro sintético con id, estado, título, cuerpo y referencia de clave. El DTO llamado público contiene dos campos, id y estado; la etiqueta nombra su forma y no autoriza publicar datos internos de la tabla de clasificación; el perfil vista contiene además título. Los nombres de perfil son elecciones internas después de otra decisión de autorización, no un parámetro libre del usuario. Si añade un atributo nuevo al registro, no se incorpora automáticamente a la salida. Si falta un campo requerido, devuelve error de contrato en vez de un objeto parcialmente válido.

```text
DB -> entidad completa -> autorización -> DTO por caso de uso -> serialización
                                                |
                                                +--> auditoría mínima separada
```

No deben incluirse secretos del servidor en bundles o valores de configuración públicos. Una variable de entorno publicada al cliente es pública aunque su nombre contenga información que parezca reservada. Distinguir variables de build y runtime; si un secreto se incorpora a un bundle o imagen, rotar y remediar evidencia, no confiar solo en retirar la variable. El laboratorio utiliza una referencia ficticia REF-LAB, no una credencial real.

## Caché y renderizado

Contenido específico de usuario/tenant requiere política de caché que preserve separación. Verificar si respuestas o páginas se comparten, cómo se parametrizan claves, cómo se invalidan al modificar permisos y si se permite guardar una respuesta personalizada. No asumir que SSR significa siempre no-cache o que un CDN conserva identidad. El módulo 16 mostró un modelo de caché contextual. En el módulo 17 el HTTP local utiliza no-store como decisión conservadora para el ejemplo; no es una prueba de comportamiento de Next.js, intermediarios o del navegador.

**Actividad:** diseña DTOs distintos para vista de contrato, listado público ficticio y auditoría, e identifica qué se conserva exclusivamente del lado servidor. Modifica una propiedad de registro de aula y comprueba la proyección sin añadir datos reales. Referencias R276, R280, R268.
