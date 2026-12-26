# 30 · Backups, retención, restauración consistente y evidencia

**Competencia:** comprender por qué tener copias no acredita capacidad de recuperar.

Una estrategia de backup debe cubrir datos, configuración, metadatos, dependencias, claves protegidas por procedimientos apropiados y versiones compatibles. No significa copiar indiscriminadamente secretos o datos personales. Determina alcance, cifrado, acceso mínimo, retención, verificación, independencia y proceso de recuperación. El patrón 3-2-1 (varias copias, distintos medios, una separada) y extensiones que añaden inmutabilidad y cero errores verificados son orientaciones conocidas, no garantía ni requisito único. Una copia puede ser ilegible, incompleta o estar cifrada con clave inaccesible.

## Punto lógico común

Una solicitud de firma ficticia genera fila DB, objeto PDF y evidencias. Si DB restaurada tiene referencia a objeto de versión posterior no presente, el sistema «arranca» pero no es consistente. Define cutover de escritura, exportación coordinada o protocolo de snapshot/versiones que permita reconciliar; la técnica exacta depende de motor y almacenamiento. En Postgres, backup base y WAL pueden recuperar punto dentro de retención bajo precondiciones; SQL Server tiene modelos de recuperación y cadena de backups según edición/configuración; SQLite backup API crea snapshot consistente de su DB, no de sistemas externos. No confundas restaurar copias de MDF en vivo con estrategia segura.

## Prueba local real de aula

El [laboratorio de consistencia](laboratorios/L26-restore.md) crea solo una DB SQLite en memoria y objetos bytes en diccionario. Inserta manifiesto hash, realiza snapshot con API nativa, modifica origen y verifica destino. Se evalúa que exista el objeto esperado y hash corresponda. Después se cambia el objeto del fixture y se comprueba que restore incompleto no pasa. Este mecanismo prueba coherencia en condiciones reducidas, no demuestra backups de producción, inmutabilidad ni durabilidad de disco.

## Contrato de restore

| Criterio | Evidencia |
|---|---|
| punto recuperado | timestamp verificable y versión |
| integridad motor | comprobación DB y restricciones |
| consistencia objetos | referencias, tamaños y hashes |
| separación | acceso y prueba negativa por tenant |
| flujo | transacción sintética no destructiva |
| tiempo/capacidad | inicio, fin, validación y carga objetivo |
| retorno | autorización y reconciliación |

Un checksum coincide si bytes coinciden con referencia; no acredita cadena de custodia si referencia se obtuvo del mismo artefacto manipulado. Separar evidencias y custodia. Prueba restauración de diferentes puntos, incluyendo pérdida de credenciales, sin operaciones sobre producción. Documentar falla es tan importante como éxito. Si no se ejecutó, NO_EJECUTADO, no PASS.

**Práctica:** consulta [módulo 27](../27-respuesta-forense-restauracion/README.md), realiza restore local del laboratorio, cambia manifiesto y explica qué faltaría para probar un sistema documental multitenant.
