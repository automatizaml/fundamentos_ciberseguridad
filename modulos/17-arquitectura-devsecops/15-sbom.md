# 17.15 — SBOM, relación transitiva e inventario entregado

[Índice](README.md) · [Laboratorio O](laboratorios/O-sbom.md)

**Objetivo:** reconstruir un grafo de componentes, determinar cobertura de inventario y contrastarlo con los materiales fijados.

Una Software Bill of Materials describe componentes y metadatos asociados a un artefacto. En procesos de entrega hay, al menos, inventario de fuentes y dependencias resueltas, inventario del build y del artefacto desplegado. La relación entre ellos importa más que una lista de nombres. Estándares como CycloneDX y SPDX definen estructuras y vocabularios; nuestro JSON de aula es original y simplificado, no es SBOM conforme a ninguna de esas especificaciones.

```mermaid
flowchart LR
    A[app] --> U[lab-util 1.2.0]
    U --> P[lab-parser 2.0.0]
```

El grafo GRAFO contiene app y ambos paquetes. Cada nodo de lock debe aparecer exactamente en el ámbito del grafo; las aristas deben apuntar a paquetes presentes y no repetirse ni referirse a sí mismas. El recorrido de app conserva un conjunto visto; detecta un componente desconectado sin entrar en un ciclo infinito. No prueba que un grafo cíclico sea inválido en todos los ecosistemas, ni determina la semántica de resolución. Ordena componentes y aristas para reproducibilidad del JSON. Cada componente contiene nombre, versión y hash de aula.

Conciliar compara el inventario esperado desde lock/grafo con el inventario que se presenta. Si falta el componente indirecto, no coincide aunque la dependencia directa esté. Que ambos provengan del mismo lock limita independencia: se demuestra consistencia del artefacto con la intención del build, no una enumeración autónoma de paquetes instalados. El ZIP no incluye paquetes reales, solo los metadatos sintéticos. En producción la generación de SBOM efectiva necesita inspección o metadatos de build de los componentes reales y una forma de ligar al artefacto mediante digest.

## Aplicar un inventario

Ante un aviso nuevo, buscar el componente por identidad (ecosistema, nombre, versión, plataforma), identificar artefactos que lo contienen, comprobar alcance runtime y remediación. No inferir que "componente listado" equivale a afectación; aplicar reglas de versión, alcance, condición y VEX cuando procede. Si inventario y runtime divergen, marcar incidencia de cobertura y obtener evidencia nueva. Registrar fecha, herramienta, esquema y digest; no conservar un inventario sin vínculo a la versión. Para privacidad, un SBOM puede exponer dependencias y detalles internos; evaluar el alcance de distribución, sin incluir información real en ejercicios.

**Actividad:** elimina una arista que conecta el componente transitivo y observa rechazo por desconexión. Cambia el inventario presentado sin cambiar el lock: conciliar devuelve False. Explica qué fuente independiente necesitarías para un contenedor real. Referencias R288, R255 y módulo 15.
