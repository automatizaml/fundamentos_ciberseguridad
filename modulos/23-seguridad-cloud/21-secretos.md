# Lección 21 — Secret managers, identidad de servicio, versiones y rotación segura

[Índice](README.md) · [Anterior](20-kms.md) · [Siguiente](22-retencion.md)

Un secreto es una credencial utilizable (password DB, token API, llave, certificado privado). Configuración no secreta (puerto, nombre servicio, env) debe separarse. Secret manager permite almacenar/versionar y autorizar retrieval según identidad, con auditoría; no garantiza que app no lo imprima o que un actor privilegiado no pueda leer. Secrets vs KMS: KMS suele realizar operaciones sobre claves sin entregar key material administrado según producto; secret store entrega secreto a workload autorizado. Evita secreto en Git, Dockerfile, build args, imagen/caché, state/plan IaC, logs, tickets y variables visibles sin necesidad. No guardar la llave de acceso al secret manager junto con secretos a proteger.

~~~text
crear v2 -> probar v2 en consumidor autorizado
 -> cambiar referencia -> retest -> retirar v1
~~~

No todas credenciales admiten dual active; DB/API puede requerir transición coordinada, pool reconnect, idempotencia y ventanas. Una rotación fallida no debe dejar app sin acceso ni devolver v1 automáticamente si comprometida; define contingencia, credenciales alternativas autorizadas y revocación. Si expusiste .env, revocar/rotar por proveedor y revisar actividad/alcance; eliminar archivo/commit no invalida secreto. No copies valor a evidencia; usa ID/version/fecha y resultado. Secret manager puede integrar rotation con funciones específicas; no confiar en que botón "rotation enabled" garantiza consumidor actualizado.

El programa modela current→pending→tested→switched→revoked. Revoke-old antes de test no cambia estado; fallo test mantiene pending. Es máquina didáctica, no almacena valores ni completa rotación. Para Firmatraza separa DB, correo, firma/evidencia y despliegue; para Deepquery token de LLM sólo conector autorizado, no todos workers; Odoo cred DB no debería coincidir con admin ni API de proveedor. Elige secret manager en función de identidad, compatibilidad, rotación y recuperación, no únicamente costo. No real API.

## Práctica y evidencia

- [Laboratorio 18: rotacion](laboratorios/18-rotacion.md) · [Código](codigo/rotacion.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R648, R649, R650 en el [catálogo de fuentes](../../docs/referencias.md).
