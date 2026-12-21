# 18.06 — Identidad de usuario, autorización por objeto, ACL y tenant

[Índice](README.md) · [Laboratorio F](laboratorios/F-identidad.md) · [Código](codigo/identidad.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio F.

La autenticación responde quién es el actor; la autorización responde qué puede hacer sobre qué recurso y bajo qué condición. Un token firmado por el sistema autentica claims conforme a su proceso de validación; un tenant indicado en la URL no es prueba de afiliación. El servidor verifica membresía activa, permisos, recurso, operación, contexto, expiración y, cuando corresponda, delegación. Después deriva tenant autorizado y lo transmite por un canal de confianza. Distinguir usuario humano, cuenta de servicio, rol SQL y propietario de objetos.

Un SaaS puede exigir políticas diferentes para documentos borradores, firmados y archivados. Una ACL por documento puede limitar un usuario aunque pertenezca a esa empresa. RLS por tenant es una base, no necesariamente la política completa: podría ser necesario combinar tenant con ACL, proyecto o finalidad. Definir comportamiento de administrador global, soporte temporal y usuario de múltiples empresas; no usar un permiso global para simplificar una consulta.

La función resolver en el modelo usa una tabla fija de actores sintéticos: Ana A autora, Bea B autora, Leo A lector, Rev A revocado. El programa comprueba que no se puede escoger otra empresa en resolución. En autorizado se exige igualdad con la identidad registrada, no simplemente un objeto Actor que declara un rol. En un sistema real, esta comprobación debe consultar una fuente de autoridad y evitar que el cliente construya esa estructura. Cambios de permisos invalidan sesiones o requieren revalidación según riesgo. Los tokens de larga vida pueden representar permisos caducos.

En firmas, autorización de firmar implica al menos acceso al objeto, rol o mandato, estado elegible, vínculo a la versión y consentimiento aplicable. En Deepquery, lectura de fragmento depende de permiso al documento padre y no sólo del namespace del vector. Trabajos asíncronos requieren revalidación al consumir: una autorización válida al encolar puede no existir al ejecutar. Ante revocación, decidir qué sucede con tareas en curso, copias ya generadas e índices.

**Prueba:** resuelve lector y verifica que puede leer pero no firmar; resuelve actor revocado, que se deniega. Intenta representar a Leo como autor con una estructura de fixture y comprueba que la autoridad fija no la acepta. No es un servicio de autenticación, no procesa credenciales; sólo prueba la relación entre estado, identidad y política.

## Referencias

R300, R301, R302; consultar [fuentes primarias y versiones](../../docs/referencias.md).
