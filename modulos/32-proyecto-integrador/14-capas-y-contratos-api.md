# 14 · Capas de software y contrato API

Separar interfaz y dominio para que la autorización no quede dispersa por controladores. app/api.py define DTO estrictos, middleware y rutas; app/service.py aplica actor, política y transacción; app/db.py encapsula conexión y diferencias SQL; app/crypto.py implementa primitivas de biblioteca y dominios; app/backup.py gestiona copia y restauración. Los test pueden llamar ASGI o dominio en concurrencia con oráculos observables.

| Ruta | Método | Acción | Requisito |
|---|---|---|---|
| /live, /ready | GET | salud | no datos ni secretos |
| /login | POST | sesión | intento acotado y credenciales ficticias |
| /me | GET | actor | bearer válido |
| /logout | POST | revocar | bearer válido; JSON vacío |
| /docs | POST/GET | crear/listar | rol/propósito y tenant |
| /docs/{id} | GET/PUT/DELETE | leer/versionar/restringir | objeto y rol |
| /docs/{id}/intent | POST | intención simulada | digest, versión, actor, idem |
| /retrieve | POST | recuperar referencias | filtro previo y propósito |
| /metrics | GET | métricas agregadas | red privada en staging |

Código HTTP: 401 falta/credencial inválida, 403 identidad válida sin capacidad, 404 ausencia u objeto no visible, 409 precondición de versión o idempotencia, 422 entrada incorrecta, 429 límite, 503 readiness. No filtrar existencia de objeto ajeno con diferentes mensajes o tiempos fácilmente distinguibles; aquí no se mide canal temporal. Un error interno entrega mensaje genérico. Documentación interactiva se deshabilita; contrato explícito y pruebas son fuente de aula. No incluir API tokens en query string ni URL.
