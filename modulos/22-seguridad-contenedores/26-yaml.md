# 26. YAML, interpolación, merge y validación de configuración efectiva

[Índice](README.md) · [Anterior](25-compose.md) · [Siguiente](27-compose-hardening.md)

**Objetivo observable:** explicar el mecanismo y sus límites; estudia loader con constructor único, scan de tokens y comparación tipo/valor por campo.

YAML representa mapas, secuencias, escalares, tags, anclas y alias; distintas bibliotecas/especificaciones tienen diferencias de typing. Un booleano debe interpretarse como booleano, no string, al validar controles. Una clave repetida crea ambigüedad: un loader permisivo puede tomar la última; un lector humano podría confiar en la primera. El programa usa SafeLoader con constructor que rechaza claves repetidas/no textuales, límite de tamaño, sin tags, alias, anclas ni interpolación. Es un perfil didáctico cerradísimo; Compose admite mecanismos que este modelo rechaza. No pretende validar archivos arbitrarios ni ser una política completa.

Compose interpola variables según fuentes y precedencia, con semánticas de valores ausentes/default según expresión; variables pueden afectar rutas, nombres, puertos o image. Un archivo override puede ampliar puertos, sustituir campos o fusionar listas dependiendo del tipo. La revisión de Git del base sin la composición final es insuficiente. En staging utiliza archivos ficticios y entorno explícito; no exportes docker compose config sobre proyectos reales porque puede mostrar variables resueltas, credenciales, rutas o información de empresa. --quiet sirve para validación sintáctica, no garantía semántica.

Ejemplo: base read_only: true y override que lo cambia a false. Un linter debe evaluar modelo efectivo y marcarlo; una inspección real del contenedor debe cruzar HostConfig y observaciones dentro de VM. Si el perfil prevé user "10001:10001" y parser acepta 0 por coerción o comparación laxa, se pierde la garantía. Las pruebas de Compose comparan valores y tipos contra contrato cerrado: privileged=true, root, campos extra, clave repetida e interpolación se rechazan. YAML no inicia un servicio.

## Consolidación práctica

Realiza el [laboratorio 19](laboratorios/19-compose_modelo.md) con [código original](codigo/compose_modelo.py). Clave duplicada, tag, alias, interpolación y privileged rechazados. No usar YAML no confiable o activar archivo. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R564, R565, R566, en [referencias](../../docs/referencias.md).
