# 45. Caso longitudinal Firmatraza: configuración segura y evidencia de firma

[Índice](README.md) · [Anterior](44-administracion-vps.md) · [Siguiente](46-deepquery.md)

Arquitectura propuesta, no inspección de tu sistema:

```text
Navegador -> HTTPS reverse proxy -> API (uid firma-api)
                                      | -> DB interna, rol de aplicación limitado
                                      | -> almacenamiento documental restringido
                                      + -> cola interna -> worker (uid firma-worker)
Administración -> red autorizada -> host
Backup worker -> repositorio separado y restauración aislada
```

Define servicios y roles por responsabilidad. Proxy no debe leer claves de firma de negocio ni datos de todos los tenants; necesita acceso a su material TLS y upstream. API requiere permisos sobre sus archivos de estado y operaciones de negocio, no escritura en código ni configuración. Worker puede requerir lectura de documentos de un job y escritura del resultado, sin capacidad de modificar arbitrariamente la evidencia histórica. No hagas que un UID separado sea el único aislamiento de tenants; las comprobaciones por objeto, RLS y transacciones siguen siendo necesarias (módulos 18–20).

Ejemplo de matriz de directorios ficticios: código de API propietario de despliegue, lectura de servicio; estado `/var/lib/firma-aula` usuario de servicio y grupo limitado; temporales privados, modo conservador; backup separado con acceso estrictamente necesario. Una unidad endurecida que usa ProtectSystem=strict puede necesitar excepciones acotadas para estado. La escritura en un PDF de otro tenant debe seguir fallando aunque el proceso tenga acceso a su almacenamiento local mediante una abstracción; se prueba en nivel de aplicación, no con el flag del unit.

El caso exige registro de firma, ID de documento y evento, resultado y contexto, no contenido del PDF ni tokens. Prueba recuperación conjunta de DB y documentos, reconciliación de hash y cadena de evidencias; en un canario simula firma con fixture, verifica acceso y rechazo, restauración y logs mínimos. No se certifica cumplimiento jurídico ni se modifica Firmatraza.

## Práctica y comprobación

Realiza el [laboratorio 24](laboratorios/24-unidad_politica.md) con [código original](codigo/unidad_politica.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R459, R436, R508 en [referencias](../../docs/referencias.md).
