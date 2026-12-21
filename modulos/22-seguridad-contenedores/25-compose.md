# 25. Compose: modelo de servicios, proyectos, redes y volúmenes

[Índice](README.md) · [Anterior](24-secretos.md) · [Siguiente](26-yaml.md)

**Objetivo observable:** explicar el mecanismo y sus límites; estudia loader con constructor único, scan de tokens y comparación tipo/valor por campo.

Compose define un modelo multi-servicio declarativo. Un proyecto agrupa recursos con nombre y labels; nombres de servicios dan identidad DNS en redes de proyecto. Modelo, ejecución y estado real son diferentes: una declaración de network, volume o image no crea nada hasta que motor/operaciones lo materializan; un contenedor existente puede pertenecer a otra revisión. Compose v2 integrado como plugin y docker-compose legado no son equivalentes en opciones/evolución. Comprueba edición del CLI y Engine. No coloques secrets o deploy productivo en el mismo repositorio de aula.

~~~yaml
# intención ilustrativa, no desplegar: imagen ficticia
services:
  api:
    image: registry.aula.invalid/api@sha256:DIGEST_APROBADO
    networks: [front, datos]
  db:
    image: registry.aula.invalid/db@sha256:DIGEST_APROBADO
    networks: [datos]
networks:
  front: {}
  datos:
    internal: true
~~~

El ejemplo es intencionalmente no resoluble. La topología limita pertenencias, no crea autorización por fila ni garantiza que db no use api por la red datos. Un reverse proxy sin conexión a datos no puede acceder directamente por red compartida, pero API multi-homed puede exponer funciones de lectura; aplica autenticación y control por recurso. El servicio db no tiene ports en el YAML; aún se requiere confirmar exposición efectiva y rutas.

El nombre de proyecto puede depender de -p, variable, top-level name o directorio, con precedencia documentada. Confundir el proyecto de staging y producción puede recrear servicios o tocar datos; fija entorno y owner, verifica contexto y nombre, nunca reutilices volúmenes reales. Archivos compose y override pueden combinar según reglas de merge; no leas sólo base. Usa config minimizado o --quiet sobre fixture autorizado, ya que config completo puede mostrar datos de interpolación. Nuestro modelo analiza YAML acotado y rechaza fuera de su perfil; no llama al CLI.

## Consolidación práctica

Realiza el [laboratorio 19](laboratorios/19-compose_modelo.md) con [código original](codigo/compose_modelo.py). Clave duplicada, tag, alias, interpolación y privileged rechazados. No usar YAML no confiable o activar archivo. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R546, R564, R565, en [referencias](../../docs/referencias.md).
