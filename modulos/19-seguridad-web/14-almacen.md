# 19.14 — Nombres, rutas, traversal y almacenamiento de objetos por tenant

[Índice](README.md) · [Laboratorio 14](laboratorios/L14-almacen.md) · [Código](codigo/almacen.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

La carga no debería determinar una ruta del sistema de archivos. Un nombre aportado por usuario puede contener caracteres especiales, rutas, separadores, Unicode ambiguo o metadatos problemáticos. El programa que concatena una ruta con nombre de entrada mezcla un identificador lógico con autoridad sobre un espacio de nombres. El control preferible es generar un identificador opaco bajo el servidor y conservar nombre original por separado, limitado y escapado cuando se muestra. Si se admiten referencias a documentos, resolver desde registro autorizado tenant+id a una clave interna, no de una ruta elegida por el cliente.

Para filesystem: una base privada determinada por configuración, directorio no escribible por actores no confiables, archivos con permisos mínimos, creación exclusiva y recurso controlado. Validar ruta real respecto de base puede ayudar cuando existe necesidad de rutas relativas, pero la comprobación no elimina por sí sola carreras TOCTOU, symlinks, cambios de directorio y particularidades de plataforma. Evitar path traversal por diseño: no exponer acceso arbitrario al filesystem, no introducir rutas completas de usuario al código, usar IDs fijos y almacenamiento controlado. En sistemas Unix, descriptor de directorio y flags apropiados pueden ayudar frente a carreras bajo threat model específico; no asumir equivalencia en Windows/macOS/Linux. Evitar escribir al webroot. No usar nombre proporcionado para cabecera HTTP sin política; salida de nombre segura se estudia descarga.

Repositorio de objetos: separar namespace por tenant y clasificación. Un prefijo de bucket/clave ayuda a organizar, pero no es autorización por sí mismo. Policies de identidad del proveedor, acceso privado, permisos por operación (leer/subir/borrar/listar), restricciones de copia y descarga, rotación, versionado y retención. URLs prefirmadas son capacidades temporales; alcance a un objeto/método, fecha de vencimiento y protección de logs. Un enlace de UI que cambia de id no decide destino real. Revalidar ACL al emitir. Una vez URL emitida hacia un almacén externo, revocación inmediata puede no ser viable según mecanismo; diseñar TTL y flujo acorde. Para operaciones de firma, separar versión original, derivada y evidencia.

almacen.py crea un TemporaryDirectory privado, genera 16 bytes aleatorios en hex más .bin, crea usando O_EXCL y 0600 y lee los bytes para comprobar integridad. No recibe nombre ni ruta externa; el directorio se elimina al salir, el archivo no se publica. Se observa longitud identificador 36, contenido y modo en ambiente POSIX. Esta práctica no prueba resistencia a carrera ante un directorio controlado por terceros, ni IAM de un bucket, y no implementa persistencia real. Los permisos deben interpretarse según plataforma; el fixture verificado es Linux/POSIX. El modo de directorio privado y un único recurso generado son supuestos.

**Práctica:** ejecuta con bytes de aula, verifica longitud y digest, dibuja mapeo tenant+doc_id → object_id. Diseña qué ocurre ante carga reemplazada, retiro de permiso, copia y eliminación; ningún paso debe tomar una ruta desde nombre de usuario.

## Referencias

R349, R352, R353; consultar [fuentes primarias](../../docs/referencias.md).
