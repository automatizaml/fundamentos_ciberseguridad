# 25 · Intención de firma: versión, idempotencia y expediente

El endpoint /docs/{id}/intent modela una manifestación explícita de intención vinculada a versión actual, digest y actor autenticado. No firma criptográficamente un PDF ni verifica identidad civil, consentimiento laboral previo, poder de representación o formalidades. No es FES/FEA de producción. Se usa para enseñar mecanismo de integridad de flujo.

El cliente lee versión y digest, confirma explícitamente, envía idempotency_key. El servidor comprueba acceso y estado, versión actual y digest calculado sobre plaintext, guarda registro y evento en una sola transacción. Si llega la misma clave para mismo actor y payload, devuelve id anterior; si cambia cuerpo, 409. La clave no debe tratarse como permiso ni secreto. En aplicación real se debe limitar su longitud, vigencia, almacenamiento y operar con retry seguro.

Ejemplo: actor revisa v1 y pestaña queda abierta; otro autorizado crea v2. El intento con v1 recibe stale_version salvo replay de una intención realmente confirmada antes del cambio. El registro histórico no se convierte en intención de v2. La respuesta de replay no es nuevo acto. Un documento suprimido deja de ser accesible aun con clave previa.

Para lotes: manifiesto congelado, poder y revisión por documento, CAS de todas las versiones, confirmación e idempotencia por conjunto, resultado por elemento. Diseñar atomicidad vs parciales explicitada al usuario. Ver [módulo 31](../31-legislacion-privacidad/README.md) y guía aplicada a firma.
