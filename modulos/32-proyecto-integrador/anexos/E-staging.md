# Gate: lista de verificaciones de staging y producción (no ejecutadas)

Realizar en sandbox propio autorizado con fixtures; resultados no pueden inferirse de regresión local. Debido a ausencia de Docker/PostgreSQL/Nginx/Prometheus, quedan abiertas verificaciones de esos motores. No acceder a infraestructura de terceros, no activar alertas ni reportes externos. Cada fila requiere evidencia, versión, entorno, owner y retest. Todas tienen estado NO_EJECUTADO.

| ID | Prueba requerida | Oráculo |
|---|---|---|
| S01 | inventario y autorización | activos/versiones/alcance reales verificados |
| S02 | baseline host Linux | cuentas, sudo, SSH y recuperación consola |
| S03 | actualizaciones y reboot | plan y disponibilidad de sandbox |
| S04 | firewall host/cloud | puertos permitidos y denegados |
| S05 | redes y DNS | rutas internas, egress, API/DB no públicos |
| S06 | CA/dominio y renovación | verificación TLS y alerta expiración |
| S07 | proxy Nginx sintaxis | nginx -t y config efectiva |
| S08 | proxy Host y forwarding | rechazos y ausencia de confianza cliente |
| S09 | proxy body/timeouts | cotas de carga sintética y errores sanos |
| S10 | Docker build | digest, lock, SBOM y runtime |
| S11 | UID/caps/NNP | inspección runtime y prueba |
| S12 | rootfs/mounts | RO, tmpfs, data exacta, no credenciales seed |
| S13 | recursos/cgroups | CPU/RSS/PID/IO observados |
| S14 | healthcheck y dependencia | ready, restart y fail closed |
| S15 | Postgres versión y auth | rol app no owner ni bypass, no admin |
| S16 | RLS nativa | contrato A/B y ausencia contexto |
| S17 | WITH CHECK y operaciones | escritura cruzada rechazada y rollback |
| S18 | pool/contexto | A→B→sin contexto, error/cancel |
| S19 | concurrencia PG | CAS e idempotencia, lock timeout |
| S20 | migraciones | compatibilidad y rollback verificado |
| S21 | IdP y MFA | flujo real, baja/revocación/recuperación |
| S22 | rate limit distribuido | no DoS interno, sin enumeración trivial |
| S23 | permisos por rol/objeto | casos positivos+negativos todas rutas |
| S24 | frontend/BFF | XSS/CSRF/cookie/CORS según diseño |
| S25 | storage PDF/objetos | validación MIME, AV, AAD/hash, ACL |
| S26 | representación/acto | versión, actor, idempotencia y expediente |
| S27 | lote y entrega | congelar manifiesto, rebote, reintento |
| S28 | autorización laboral | previa, alternativa papel si corresponde |
| S29 | acceso DT/entrega | procedimiento y evidencia jurídica |
| S30 | RAG vector/ACL | filtro, revocación, citas, cache y tool |
| S31 | KMS/rotación | clave vieja recuperable, acceso limitado |
| S32 | backup independiente | dominio de falla distinto y cifrado |
| S33 | PostgreSQL PITR | checkpoint, WAL, consistencia |
| S34 | restore objetos/índice | no reaparición, sesiones revocadas |
| S35 | DR y RTO/RPO | función real con tiempos medidos |
| S36 | ledger/ancla externos | autenticidad, frescura y completitud |
| S37 | logs y traces mínimos | ausencia de secretos, acceso y retención |
| S38 | Prometheus/promtool | reglas, scrape y alerta privada |
| S39 | SLO y carga | ventana, denominador, percentiles |
| S40 | SIEM e incidentes | ejercicio con responsables y tiempos |
| S41 | CI SAST/SCA | locks/hash, SBOM, firma provenance |
| S42 | despliegue/rollback | canary con criterios y reversibilidad |
| S43 | privacidad/derechos | matriz tratamiento, plazo, retención |
| S44 | proveedores/transferencia | contratos, localización y salida |
| S45 | aplicabilidad ANCI/DT/sector | opinión competente y fecha |
| S46 | evaluación final | riesgo residual, revisión independiente |
| S47 | dirección | aceptación documentada y plan seguimiento |
| S48 | continuidad operativa | suplentes, monitoreo, soporte y retest |

Estado global **HOLD**. Un resultado futuro local favorable no autoriza release; comprobar entorno del artefacto, criterios reales y autoridad.
