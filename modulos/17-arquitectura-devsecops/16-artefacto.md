# 17.16 — Artefactos reproducibles, hashes y promoción por contenido

[Índice](README.md) · [Laboratorio P](laboratorios/P-artefacto.md)

**Objetivo:** construir bytes reproducibles y distinguir identidad del artefacto de ejecución segura.

En una cadena de entrega probar una versión y desplegar otra rompe el vínculo de evidencia. Un tag de imagen, nombre de ZIP o nombre de rama puede referirse a contenido distinto con el tiempo. El digest de bytes identifica un contenido exacto, mientras que la revisión de fuente identifica los materiales que lo producen. Un build reproducible busca que entradas y entorno fijados generen bytes iguales. No basta conocer el hash si cualquier actor puede reemplazar los bytes y el hash esperado conjuntamente.

artefacto.py construye un ZIP real en memoria con cuatro archivos permitidos: app.py (fuente mínima de aula), deps.json, sbom.json y README.txt. No hay archivos de sistema ni credenciales; no se extrae ni ejecuta el ZIP. El manifiesto calcula SHA-256 de cada contenido. La construcción ordena nombres, usa ZIP_STORED, fecha fija 2000-01-01 y atributos POSIX fijos. Los objetos JSON se serializan de forma estable para este dominio (claves ordenadas, UTF-8 ASCII escapado, sin NaN), sin afirmar canonicalización estándar universal.

```text
fuentes -> manifiesto por nombre -> ZIP de metadatos fijados
       -> SHA-256 de ZIP -> candidato identificado
```

Comprobación: primero límites de tamaño y formato, lista exacta de entradas sin duplicados, tamaño máximo por archivo y modo ZIP_STORED; después hash por miembro. No extraer archivos ni usar input arbitrario. Modificar README.txt cambia el hash del miembro y del archivo. Una copia de los mismos archivos en orden de diccionario distinto genera exactamente los mismos bytes por el orden de escritura. El hash observado se documenta con entorno; reproducibilidad se verificó en la misma implementación Python, no en todos los sistemas/builders. Dos ZIP con igual contenido pero otros metadatos pueden tener diferente digest, punto relevante para el gate.

## Identidad, autenticidad y conformidad

El manifiesto de contenidos solo atestigua igualdad con una expectativa seleccionada; el hash del ZIP detecta sustitución de metadatos o empaquetado. No acreditan autor, origen, revisión correcta, licencia de las dependencias ni seguridad del runtime. Se necesita proteger la fuente de digests y el mecanismo de aprobación. Una firma ligada a la identidad del builder y una cadena de confianza revisada podrían reforzar autenticidad; módulo 12 estudió firmas y sellado de tiempo. No firmar con credenciales reales en el presente ejercicio.

Promover el mismo artefacto verificado de una etapa a otra evita confundir reconstrucción con promoción. Si cambia configuración relevante, la evidencia de comportamiento puede dejar de aplicar incluso con los mismos bytes de aplicación. Verificar parámetros de ambiente y políticas por separado.

**Actividad:** construye dos ZIP en memoria, compara hash y bytes, cambia un texto ficticio del manifiesto y comprueba rechazo. Explica por qué no se libera el artefacto aunque sea reproducible. Referencias R289, R267, R290.
