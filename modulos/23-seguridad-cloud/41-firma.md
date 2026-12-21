# Lección 41 — Caso Firmatraza: seguridad de VPS, documentos y evidencias

[Índice](README.md) · [Anterior](40-oci-vps.md) · [Siguiente](42-deepquery.md)

Diseño propuesto y no inspección de tus sistemas:
~~~text
cliente HTTPS -> proxy/edge -> API (identidad mínima, ACL)
                                  -> PostgreSQL privada
                                  -> storage documentos/versiones
                                  -> cola privada -> worker firma/correo
gestión -> identidad nominativa + JIT -> VPS/servicio
backups y logs -> dominio separado, restauración y custodia
~~~
Los documentos firmados son activos críticos y pueden contener información personal. TLS, cifrado at-rest y firma de negocio son garantías distintas; no asumir FEA/legalidad por uso de cloud KMS. Define documentación de consentimiento/transacción y evidencia de firma conforme a aplicación (módulos 12/20 y normativa correspondiente). API autoriza tenant/documento antes de descargar, incluso si bucket privado; prefirmada corta para versión exacta, evitar que URL se registre o correo incluya contenido innecesario. Worker no tiene rol IAM administrador ni acceso a todo tenant si diseño puede delimitar. Custodia llave de firma/evidencia distinta de TLS y DB.

Si 1000 firmas/día y promedio 5 MB de ejemplo, 5 GB/día, 150 GB por 30 días sin versiones/copias. Una sola copia adicional duplica volumen promedio, antes de metadata/compresión. Backups requieren DB+PDF+eventos coherentes con hash y clave recuperable; no borrar históricos por default. Propone RPO/RTO a validar por cliente y negocio: por ejemplo RPO 15 min/RTO 60 min para escenario ficticio, con restore medido; no garantía de servicio. Define negativos: tenant B no accede objeto A, URL vence, ciphertext con AAD ajena falla, backup writer no borra, DB no pública, release no autoriza sin test. Script envelope y objetos muestran controles locales; arquitectura real requiere staging autorizado.

## Práctica y evidencia

- [Laboratorio 16: envelope](laboratorios/16-envelope.md) · [Código](codigo/envelope.py)
- [Laboratorio 17: llaves](laboratorios/17-llaves.md) · [Código](codigo/llaves.py)
- [Laboratorio 19: retencion](laboratorios/19-retencion.md) · [Código](codigo/retencion.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R637, R643, R679 en el [catálogo de fuentes](../../docs/referencias.md).
