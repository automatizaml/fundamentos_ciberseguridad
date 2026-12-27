# Soluciones orientativas

1. TLS autentica servidor con CA/nombre/vigencia, protege hop; proxy termina TLS. Sesión autentica actor; autorización verifica tenant/rol/objeto/propósito. TLS no corrige fuga cross-tenant.
2. SQLite serializa escritores, WAL y backup reales, sin RLS nativa. PG RLS añade política USING/WITH CHECK y FORCE, runtime no owner/super/BYPASSRLS, contexto transaccional. GUC puede fijarla cuenta app; no protección contra ejecución SQL arbitraria. Nativo pendiente.
3. Scrypt salteado y costoso para passwords, token 32 bytes CSPRNG hash por alta entropía. AES-GCM autentica ciphertext bajo llave+nonce, AAD tenant/doc/version; cambiar uno falla. Rotación nueva llave y anteriores para recovery.
4. UPDATE CAS sólo versión esperada; concurrentes uno gana. Idempotencia por tenant/actor/clave con payload igual devuelve acto previo; cambio 409. V1 no firma V2. Intención no es firma real.
5. RTO tiempo a función restaurada, RPO diferencia outage/checkpoint, SLO proporción y ventana, gate evidencia no aprobación. Ejemplo 900/180 s, burn 2, HOLD por staging.

**Prácticas:** ejecutar todos los tests, confirmar status demo. Para caso adicional, usar mismo tenant con propósito HR no propietario (404) y otro autorizado (200); comprobar lista y retrieve. Hacer rollback forzado y comprobar número de filas. Snapshot antes de supresión, ledger posterior, restore candidata, no sesiones vigentes, ready 503. Alterar evento audit provoca fallo; truncar sufijo puede permanecer válido sin ancla externa. Manifest detecta cambio/añadido pero no certifica build; Ed25519 efímera no release.

**Proyecto:** una propuesta sólida no utiliza POSTGRES admin en API, no publica DB/métricas, no deja secrets al build, provee copia independiente y KMS recuperable, evalúa alcances/fecha legal con fuentes, registra límites de pruebas no realizadas. La revisión final aún es humana.
