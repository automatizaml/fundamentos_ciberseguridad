# 4.9 — Git, reproducibilidad y cambios revisados

[Índice](README.md) · [Anterior](08-pruebas.md)

**Objetivo:** versionar cambios, revisar lo que se va a confirmar y asociar pruebas a una versión; delimitar qué garantías aporta Git.

## Git como historial local

Git registra instantáneas de contenido y metadatos con relaciones entre commits. Un árbol de trabajo contiene los archivos editables; el índice (staging) representa lo que se prepara para el próximo commit; HEAD identifica posición actual (normalmente rama). Una rama es referencia móvil a commit. Un repositorio puede ser íntegramente local: no requiere GitHub ni conexión.

```mermaid
flowchart LR
    W[Árbol de trabajo] -->|git add ruta| I[Índice]
    I -->|git commit| H[Historial local]
    W --> D[git diff]
    I --> S[git diff --cached]
```

git diff normalmente compara cambios no preparados del árbol con índice; git diff --cached compara índice con HEAD. git status informa archivos cambiados, preparados y no rastreados. Un commit debe corresponder a un objetivo, con una descripción y evidencia de pruebas. Antes de confirmar, revisa exactamente rutas y contenido; no uses git add . por costumbre en proyecto con posibles secretos.

## Qué protege

El identificador de commit relaciona una versión con su contenido/historial según modelo de Git, pero la identidad de autor o mensaje no autentica por sí sola a una persona. La firma de commits, protecciones de rama, revisiones y permisos son controles distintos (no configurados en este laboratorio). Si un repositorio público contiene datos confidenciales, eliminar el archivo en un commit posterior no garantiza eliminación de versiones anteriores o copias. .gitignore evita que archivos no rastreados coincidentes se agreguen normalmente, no borra ni protege los ya rastreados. No almacenes secretos reales en un repositorio.

En [04-H](laboratorios/04H-git.md) construimos un repositorio temporal aislado, con identidad ficticia local y sin remoto. Se prueba una función, se registra commit y luego un cambio controlado con prueba y diff. No se altera el repositorio real del curso ni configuración global.

## Dependencias y entorno

Un entorno reproducible incluye versión del lenguaje, plataforma, herramientas, paquetes y su procedencia. En Python, `python3 -m venv .venv` crea entorno separado para dependencias cuando la instalación permite venv. Activarlo modifica configuración de shell para resolver intérprete; es opcional usar ruta explícita al Python del entorno. No es aislamiento de red, sistema de archivos, privilegios ni malware. Los programas del módulo solo necesitan biblioteca estándar.

Un archivo de requisitos o lock identifica paquetes/versiones según herramienta; no prueba que estén libres de vulnerabilidades o que un paquete sea legítimo. El nombre y origen, hash de artefacto, revisión de dependencias, auditoría y pruebas de integración son controles complementarios. Evita ejecutar instaladores de procedencia desconocida o actualizar toda una producción automáticamente. En módulos posteriores hablaremos de SBOM y pipelines defensivos.

## Revisar una entrega

Una secuencia mínima: verificar rama y estado, limitar archivos, ejecutar suite, inspeccionar diff, confirmar, registrar versión de entorno y resultados. Si falla, conservar caso y corregir en copia. Un workflow CI ejecuta trabajo definido por repositorio y runners; merece revisión de permisos, secretos, fuentes y alcance. No se activa CI externa en este módulo (solo pruebas locales).

**Práctica:** [04-H](laboratorios/04H-git.md), consulta [catálogo Git](anexos/D-git-pruebas.md). Explica la diferencia entre historial, protección de referencia de integridad y respaldo recuperable.

**Fuentes:** R40, R41 y R38.
