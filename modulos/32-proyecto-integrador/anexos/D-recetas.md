# Recetas de diagnóstico: síntoma → evidencia → retest

No actuar sobre activos productivos. Síntomas y respuestas son guías para sandbox con datos ficticios. Nunca quitar seguridad para hacer pasar una prueba.

| # | Síntoma | Consultar y causa | Retest |
|---:|---|---|---|
| 1 | init falla | directorio ya existe; evitar sobrescritura | nuevo temporal |
| 2 | venv error | versión y disponibilidad lock | regresión completa |
| 3 | /live 200 /ready 503 | DB/flag restore | candidato queda cerrado |
| 4 | certificate verify failed | SAN, CA, fecha | trust CA propia, negativo sin CA |
| 5 | host incorrecto 400 | Host, proxy | positivo lab.test |
| 6 | bind ocupado | ss puerto propio | puerto autorizado distinto o cerrar propio |
| 7 | edge no arranca | UID, tmpfs, config, cert key perms | nginx -t y health |
| 8 | DB expuesta | ports/NAT/firewall | loopback o no publicada |
| 9 | API publicada | compose config/ports | quitar publicación en aula y probar |
| 10 | /metrics público | regla edge y ruta normalizada | 404 por proxy |
| 11 | timeout login | KDF, recursos y rate | perf/carga propia |
| 12 | 429 usuario válido | ventana de intentos/cap sesión | esperar y revocar por flujo |
| 13 | token no válido | expiración/formato/revocación | login legítimo, no reutilizar |
| 14 | token en logs | logger/proxy/APM | marker ficticio no aparece |
| 15 | X-Tenant altera acceso | confianza incorrecta | L10 |
| 16 | manager B accede A | filtro/RLS/ACL | bloquear release, negativos por ruta |
| 17 | reader modifica | roles, objeto | L11 |
| 18 | HR visible al ajeno | owner/propósito | listar y leer negativo |
| 19 | campo extra aceptado | DTO strict | 422 y sin echo |
| 20 | gran body procesado | límites JSON/borde | 413 fixture |
| 21 | texto Unicode supera bytes | límite final y rollback | L16 |
| 22 | update obsoleto pasa | WHERE expected_version | dos writers L15 |
| 23 | contador incrementa tras falla | transacción | L16 |
| 24 | tag inválido | CT/AAD/kid/nonce | contener; no devolver texto |
| 25 | nueva llave rompe vieja | keyring y retención | L12 |
| 26 | digest equivocado | bytes exactos y versión | intención rechazada |
| 27 | reintento duplica | constraint idem/scope | L18 |
| 28 | intent v1 tras v2 | CAS/lectura estado | 409 |
| 29 | RAG trae B | ACL antes de scoring/índice | L19 |
| 30 | RAG trae suprimido | deleted/derivados/cache | L20 |
| 31 | cadena audit inválida | ancla externa/llave y estado | revisar sin reescribir |
| 32 | cadena trunca sin falla | ancla ausente | comparar secuencia esperada |
| 33 | backup no consistente | API motor/WAL | snapshot e integrity_check |
| 34 | sobre alterado | tag | candidato no creado |
| 35 | restore reactivó sesión | revocación | test restore y 503 |
| 36 | restore revive doc | ledger frescura | restricción y derivados |
| 37 | restore sobre activo | ruta de destino | rechazo existente |
| 38 | RTO bajo pero función falla | test funcional | HOLD |
| 39 | SLO verde sin requests | denominador 0 | NO_DATA |
| 40 | alerta 5xx | causa DB/AEAD/proxy | salud + investigación |
| 41 | métrica cardinalidad alta | labels doc/tenant | agregar por clase |
| 42 | PG rol admin | rol efectivo/BYPASSRLS | rol mínimo, contrato |
| 43 | PG sin contexto ve filas | políticas/owner | contrato RLS |
| 44 | PG A->B filtra mal | pool/SET LOCAL | prueba reuso |
| 45 | PG write cross | WITH CHECK | fallo esperado |
| 46 | YAML pasa daemon falla | version config y runtime | resolver, no quitar NNP |
| 47 | paquete coincide pero vulnerable | contexto CVE/advisory | revisión y retest |
| 48 | manifest cambió | paths/bytes/commit | no firmar sin revisión |
| 49 | replay artefacto antiguo firmado | vigencia/provenance | gate stale |
| 50 | gate PASS sin staging | scope/evidencia/fecha | HOLD y revisión humana |

