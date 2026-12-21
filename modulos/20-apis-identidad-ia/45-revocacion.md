# 20.45 — Revocación, logout OIDC y cálculo del SLA de baja

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L09-sesion.md) · [Código](codigo/sesion.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Revocación es un flujo distribuido

Logout RP termina la sesión de esa aplicación; logout del proveedor y otras RP pueden requerir mecanismos OIDC específicos (RP-initiated, front-channel/back-channel según soporte y perfil). No asumir que al borrar cookie desaparece refresh o access. Identidad organizacional baja, revoca sesiones, refresh, keys vinculadas, permisos DB/índice, cachés, conexiones y trabajos. Diferencia cierre voluntario de dispositivo, expiración, baja administrativa, compromiso y recuperación. El alcance (una sesión, familia, sujeto, integración, tenant) depende de evento.

Supón token expira en 300, baja en 100; key cache 60, permiso cache 30, cola demora 120. No sumar todos mecánicamente: la última operación permitida depende de cada ruta y de si revalida al ejecutar. JWT sólo local con exp 300 puede aceptar hasta 299; con estado por solicitud podría fallar inmediatamente después de propagación; cache de permisos podría extender hasta su TTL si no invalida; job autorizado en 99 ejecutado en 219 no debería tener permiso por antiguo si revalida. Dibuja rutas y define máximo de sus ventanas de revocación y un presupuesto de latencia. Medir p95 y máximo; una ruta asíncrona ignorada invalida garantía.

### Plan de emergencia

Ante sospecha de exposición, identificar credencial/familia/issuer/tenant, cortar uso, invalidar cache y rotar key según alcance, conservar evidencia sin tokens, reautenticar cuentas necesarias, verificar rutas de API y jobs. No rotar todo indiscriminadamente sin plan de continuidad; compromiso de clave de firma puede exigir acción inmediata amplia. Nunca permitir firma con error de auth por mantener servicio. Mantener contacto y responsable de IdP, DB, proxy, conectores y soporte. Verificar no aparecen tokens en observabilidad tras mitigación.

Sesion.py muestra revocación y versión en memoria, refresh.py familia revocada, provision.py incremento de versión; API ASGI comprueba baja de A. No demuestra propagación distribuida, logout IdP ni eventos. Staging medir desde t0 a rechazo de todas rutas y sesiones/dispositivos autorizados, revocar solo fixtures, revisar si otros tenants siguen funcionando; restauración de estado según procedimiento de cuenta de aula.

**Pregunta:** una métrica de logout de UI no es SLA de baja. Medir últimos accesos aceptados por cada componente relevante, incluidas tareas y caches.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L09-sesion.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R394, R412, R397 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
