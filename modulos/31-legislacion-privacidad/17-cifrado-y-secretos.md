# 17 · Confidencialidad, cifrado y administración de llaves

TLS protege el transporte entre puntos concretos; el proxy termina una sesión y puede ver texto claro. Cifrado en disco protege ciertos escenarios de acceso a soportes apagados, no las consultas autorizadas desde un servidor comprometido. Cifrar un documento a nivel de aplicación introduce dependencia de llaves y límites a búsqueda/indexación. Elegir controles según amenaza, no según marketing.

Para Firmatraza: HTTPS cliente-proxy; enlace interno según riesgo; documentos en objetos cifrados; metadatos estrictamente necesarios; copias separadas; llaves fuera del repositorio y del almacenamiento de objetos cuando sea posible. Usar cifrado autenticado de biblioteca, nunca algoritmos propios; estudiar [módulo 10](../10-criptografia-aplicada/README.md).

**Separación DEK/KEK:** cada dato o grupo recibe llave de datos (DEK); la llave maestra KEK envuelve la DEK. Rotar KEK no implica necesariamente recifrar todo el contenido, pero requiere validar recuperación, permisos y procedimiento. Una llave compartida entre tenants amplía impacto; una por tenant agrega complejidad y no garantiza aislamiento si el mismo proceso puede pedir todas.

Prueba de recuperación: ¿se puede restaurar copia antigua tras rotación? ¿Quién tiene permiso para desencriptar? ¿Se pueden recuperar llaves sin entregar secretos en logs? ¿Qué pasa al cerrar un tenant con obligaciones de conservación? La destrucción criptográfica requiere considerar copias de todas las llaves y datos residuales; no afirmar borrado irrecuperable sin evidencia.

[L16](laboratorios/L16-seudonimos.md) usa HMAC para ilustrar correlación controlada, **no cifrado reversible ni anonimización**. No usar el RUT como entrada de hash sin secreto debido a su espacio reducido. Para la gestión real de proyectos revisar los módulos 10, 11 y 23.
