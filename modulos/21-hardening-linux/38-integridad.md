# 38. Integridad de archivos, baseline, procedencia y deriva

[Índice](README.md) · [Anterior](37-relojes.md) · [Siguiente](39-restore.md)

SHA-256 produce un digest de 256 bits; el resultado hexadecimal ocupa 64 caracteres. Si cambias un byte en tu archivo de fixture, el digest esperado cambia. La probabilidad de colisión accidental es despreciable para el volumen didáctico. Sin embargo, un hash que reside junto al archivo y puede ser reemplazado por quien modifica la configuración no prueba la autenticidad de esa configuración. El manifiesto de referencia requiere acceso restringido, evidencia de procedencia (por ejemplo commit aprobado y firma cuando aplique), registro de hora y revisión fuera del host.

Una buena baseline incluye versión, distribución, propietario, grupo, permisos, ACL si aplican, hash de archivos no sensibles elegidos, política esperada, contexto y excepciones aprobadas. El hash no revela el significado semántico de una configuración; algunos cambios son seguros (comentario) y otros no (precedencia de un drop-in). Un reporte de deriva debe distinguir esos casos y priorizar controles, no líneas cambiadas. Para evitar introducir secretos en el inventario, no copies archivos de credenciales ni generes hashes de contraseñas de baja entropía para intentar «anonimizarlas». Excluye secretos y registra en su lugar ID/versiones y metadatos autorizados.

El ejemplo modifica contenido propio de `version=1` a `version=2`. Se verifica variación, longitud y reproducibilidad; no se compara el contenido de /etc ni se verifica una firma. Un sistema FIM operativo necesita baseline fuera del alcance del servicio monitoreado, límites de volumen y proceso de cambios autorizados. No aceptes automáticamente toda nueva huella como nueva referencia: primero explica el cambio.

## Práctica y comprobación

Realiza el [laboratorio 34](laboratorios/34-integridad.md) con [código original](codigo/integridad.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R505, R436, R497 en [referencias](../../docs/referencias.md).
