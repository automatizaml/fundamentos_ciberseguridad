# 17. Sysctl: políticas de kernel, persistencia y rollback

[Índice](README.md) · [Anterior](16-mounts.md) · [Siguiente](18-pam.md)

### Cambiar parámetros es cambiar comportamiento de kernel

sysctl expone parámetros mediante /proc/sys. Lectura de valor es evidencia actual dentro de contexto/namespaces; archivos sysctl.d o sysctl.conf son estado declarado, pueden aplicarse en orden específico al arrancar o por herramientas. Un valor persistente no implica que esté activo, y un valor activo puede desaparecer tras reboot. No ejecutar sysctl --system sólo para consultar: aplica configuraciones. No escribir a /proc/sys del aula. La semántica cambia según kernel, distribución, módulos habilitados y topología. Documentar valor anterior, pretendido, razón y alcance, compatibilidad y rollback. Consulta documentación exacta.

| Parámetro | Intención ilustrativa | Precaución |
|---|---|---|
| fs.protected_symlinks | Restringir ciertos enlaces en dirs sticky/writable | No reemplaza apertura segura/ACL |
| fs.protected_hardlinks | Reducir enlaces a archivos ajenos bajo reglas | No elimina todos riesgos de paths |
| kernel.yama.ptrace_scope | Política ptrace Yama si disponible | Puede afectar depuración; LSM/nivel |
| net.ipv4.ip_forward | Forwarding IPv4 | Router, Docker, VPN pueden requerirlo |

No afirmar que un valor concreto es universal: modelo de VPS aplicación sin función router. ipv6 tiene parámetros propios; no desactivar IPv6 indiscriminadamente para "asegurar" host, revisar dual-stack y reglas. rp_filter, redirects, routing y interfaces se deben razonar en función del tráfico asimétrico, VPN y bridges. Un hardening mal copiado puede romper comunicación legítima o recuperación. Configuración de Docker puede modificar forwarding; el módulo 22 trata integración.

### Laboratorio

Sysctl_modelo.py evalúa mapa sintético con symlinks/hardlinks igual, ip_forward 1 REVISAR y ptrace_scope ausente PENDIENTE. No consulta ni cambia sysctl real. Prueba valores exactos, ausencia y contexto; el resultado especifica diferencia, no vulnerabilidad confirmada. En staging autorizado puede leerse un parámetro concreto con sysctl clave, revisar fuentes de configuración de esa clave sin exponer datos innecesarios, documentar valor y retest. Si el kernel no ofrece clave, clasificar no aplicable o evidencia pendiente según perfil, no forzar escritura. Cambiar un parámetro requiere plan y consola.

**Pregunta:** ¿ip_forward=1 es siempre error? No. Puede ser requisito de router/túnel/contenedores. Riesgo depende de rol, red, firewall y autoridad.

## Práctica y comprobación

Realiza el [laboratorio 16](laboratorios/16-sysctl_modelo.md) con [código original](codigo/sysctl_modelo.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R467, R468, R469 en [referencias](../../docs/referencias.md).
