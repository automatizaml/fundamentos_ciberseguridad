# 18.15 — Red, pg_hba.conf, TLS, SCRAM, secretos y conexión segura

[Índice](README.md) · [Laboratorio O](laboratorios/O-conexion.md) · [Código](codigo/conexion.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio O.

Un servidor PostgreSQL en VPS no debe estar expuesto directamente a internet por conveniencia de desarrollo. Preferir un segmento privado, socket local o canal privado con ACL explícita. Diferenciar listen_addresses (interfaces donde escucha), firewall/rutas (quién llega), HBA (cómo se autentica una conexión que llega), TLS (confidencialidad y autenticidad del transporte) y permisos SQL (qué puede hacer la sesión autenticada). Un firewall correcto no sustituye SQL ni autenticación.

En pg_hba.conf el motor evalúa entradas en orden, y elige la primera que coincide según tipo, base, rol y dirección. No sigue probando líneas porque el método de esa entrada haya fallado. hostssl exige conexión TLS, no garantiza por sí solo que el cliente valide al servidor. Diseñar reglas específicas para cuentas y subredes privadas propias; evitar trust y redes universales en producción. Para una base en misma máquina, un socket Unix en directorio protegido puede reducir exposición; autenticación peer depende de identidad del SO. Revisar reglas IPv4 e IPv6 y si hay endpoints de backup/replicación. La vista pg_hba_file_rules ayuda a detectar errores de sintaxis, pero no demuestra que una regla futura sea la efectiva ni que se hayan aplicado cambios.

libpq tiene sslmode: disable, allow, prefer, require, verify-ca y verify-full; no son niveles equivalentes. prefer puede usar conexión sin TLS según negociación; require solicita TLS, pero no debe usarse como prueba suficiente de identidad del servidor; en ciertas configuraciones presencia de CA afecta el comportamiento. verify-ca comprueba cadena, verify-full añade verificación de nombre/identidad según libpq. Para conexión TCP de producción con TLS, diseñar verify-full, CA correctamente distribuida, nombre válido, rotación/expiración y verificación negativa mediante entorno propio. En socket Unix, sslmode no aplica del mismo modo; no confundir el laboratorio local sin TCP con un TLS correcto.

SCRAM-SHA-256 es un mecanismo de autenticación por contraseña basado en reto-respuesta con verificadores; no protege por sí mismo la consulta o el resultado. Contraseñas aleatorias de servicio, rotación documentada, cuentas distintas por función y autenticación sin contraseñas cuando el proveedor lo permite. No registrar URI con contraseña, variables de entorno ni pg_authid. El archivo .env no debería quedar bajo webroot o en repositorio; restringir permisos y preferir entrega de secretos con referencia. Si se expone una credencial, revocar/rotar, revisar sesiones y logs autorizados, no limitarse a eliminar el archivo. Rotar conexiones/pools de manera compatible con disponibilidad.

Presupuesto: connect_timeout limita apertura; statement_timeout limita ejecución de instrucciones; lock_timeout espera de locks; idle_in_transaction_session_timeout protege transacciones olvidadas. Configurar por rol/servicio según carga, no subir todos los timeouts tras un error. El límite de query no incluye todo el tiempo de espera en pool; medir ambos. Una conexión a una réplica puede estar atrasada: no usarla para decisiones de autorización que requieren lectura fresca sin un contrato explícito de consistencia.

conexion.py compara una configuración ficticia con propiedades esperadas. El estándar de aula exige CA y host validados, máximo de pool y timeout, rol mínimo y referencia de secreto. Las banderas son afirmaciones del fixture: no se observó verificación de certificado ni HBA real. Para pasar producción se necesita evidencia de configuración efectiva y pruebas de aceptación/rechazo propias.

## Referencias

R314, R315, R316, R317; consultar [fuentes primarias y versiones](../../docs/referencias.md).
