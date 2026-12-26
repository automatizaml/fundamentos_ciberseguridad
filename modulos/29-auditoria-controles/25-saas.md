# 25. Prueba de contrato de acceso multitenant real de aula

[Índice](README.md)

**Objetivo: implementar prueba positiva/negativa y explicar límites.**

## Desarrollo

SQLite en memoria crea doc(tenant,id,status) con PK compuesta; filas a/d1 signed y b/d1 pending. El modelo get() recibe bound (identidad ya confiable en contrato) y requested, role; si no coinciden o rol no reader devuelve DENY. Query parametrizada tenant/id, no concatenación. Usuario a sólo obtiene signed, b pending, a solicitando b DENY, invitado DENY, id inexistente NOT_FOUND. Esto ejecuta base real, pero capa app de aula, no prueba autenticación, RLS PostgreSQL, HTTP, ACL storage, token o producción. El bound debe provenir de contexto servidor, no dato de cliente.

Diseñar test de autorización real: tenant separado, recurso conocido, principal mínimo, rol permitido, sesión revocada, acceso a PDF/objeto, metadato y lista paginada; no utilizar IDs de clientes reales. En PG verificar role sin BYPASSRLS y políticas, aplicar método de M18. Si un caso negativo retorna 404 por objeto que nunca existió, no demuestra aislamiento; confirmar recurso en sesión autorizada primero. 

## Práctica y referencias

Ejercicio: ejecutar contrato y explicar cada resultado; planificar dos casos faltantes (revocación y objetos). Referencias OWASP ASVS, PostgreSQL 17.

[Fuentes oficiales](referencia/fuentes.md).
