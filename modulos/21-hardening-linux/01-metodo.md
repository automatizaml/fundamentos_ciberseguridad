# 01. Hardening como ingeniería de reducción de riesgo

[Índice](README.md) · [Siguiente](02-modelo-linux.md)

### Qué queremos proteger

El hardening no es una lista de comandos que se ejecuta una vez. Es el proceso continuo de reducir superficie de ataque, limitar la autoridad de procesos y usuarios, controlar cambios, registrar evidencia y garantizar recuperación. En un VPS donde conviven una API FastAPI, un frontend Next.js, PostgreSQL, Redis y workers, un incidente en un componente no debería conceder automáticamente acceso al host, a todos los secretos o a datos de todos los clientes. La defensa se diseña desde límites de confianza, no sólo desde el firewall.

La pregunta tecnológica no es «¿cuántos controles activé?», sino «¿qué operación no autorizada impide cada control y cómo comprobarlo?». Ejemplo: un worker que lee PDFs debe leer únicamente entrada ya autorizada, escribir resultados en ubicación específica y no poseer clave de firma JWT, credenciales de correo, Docker socket o acceso de administrador. Si un parser falla, su autoridad queda confinada en la medida en que los controles se aplican efectivamente. Un hardening no corrige por sí solo un IDOR en la API ni reemplaza RLS en PostgreSQL.

| Activo | Amenaza | Control | Evidencia |
|---|---|---|---|
| SSH | Acceso administrativo indebido | Identidad, llaves y alcance de red | Config efectiva y login legítimo/rechazado |
| Credenciales de servicios | Lectura por otra cuenta | Permisos, gestor, separación de procesos | ACL/lectura con identidad real de staging |
| Worker | Consumo excesivo y autoridad amplia | cgroups, sandbox, mínimo privilegio | Pruebas de límite y tarea válida |
| Actualizaciones | Código vulnerable o repositorio no confiable | Firma, avisos, cambio controlado | Versión, retest y reinicio |
| Datos | Pérdida o corrupción | Copias, integridad, restauración | Restauración verificada |

### Método de trabajo

Inventario primero, riesgo y baseline segundo, preflight y recuperación tercero, cambio gradual cuarto, verificación quinto. Un baseline es estado esperado de la función del servidor; no una plantilla universal. Un router puede requerir forwarding; un VPS de aplicación puede no requerirlo; Docker tiene requisitos propios. No copies un sysctl o política de firewall sin entender topología. El módulo 19 estudia egreso y archivos, el 20 identidad; ahora impone frontera OS.

Baseline.py compara mapa ilustrativo con evidencia sintética: COINCIDE si igual, REVISAR si distinta y NO_OBSERVADO si falta. La falta de observación no equivale a inseguridad confirmada ni a aprobación. La prueba no inspecciona ningún host. Priorizar controles que protegen activos de mayor valor y reducir superficie sin romper negocio. Aplica versionado, owner, fecha, justificación, prueba positiva y negativa y rollback. CIS o DISA pueden orientar, no certificarse por replicar un checklist; verifica edición y perfil aplicables.

**Pregunta:** un reporte dice 95% de controles, pero SSH administrativo carece de mecanismo de recuperación. ¿Está listo? No: un fallo crítico de continuidad/autoridad puede bloquear release aunque pasen muchos controles.

## Práctica y comprobación

Realiza el [laboratorio 01](laboratorios/01-baseline.md) con [código original](codigo/baseline.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R436, R437, R438 en [referencias](../../docs/referencias.md).
