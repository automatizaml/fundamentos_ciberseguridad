# 23. Prevenir el bloqueo remoto: consola, canary y rollback

[Índice](README.md) · [Anterior](22-sshd-politica.md) · [Siguiente](24-sudo.md)

### Hardening remoto es cambio de disponibilidad

El error más costoso al administrar un VPS suele ser perder el único camino de entrada. Antes de modificar SSH, firewall, PAM, sudo, routing, montaje crítico o boot, confirma que posees consola fuera de banda del proveedor, credencial de rescate y procedimiento probado; conserva sesión existente, registra identidad de administrador alternativa y copia de configuración, ventana aprobada, dependencia de VPN/cloud firewall. No considerar snapshot como único backup sin verificar restauración. Una sesión SSH actual no garantiza nueva sesión ni recuperación si se corta. No deshabilitar password/root antes de comprobar acceso nuevo autorizado con llave y sudo limitado.

```mermaid
flowchart TD
 A[Inventario y autorización] --> B{Consola + respaldo + plan}
 B -->|Falta| X[Bloquear cambio]
 B -->|Sí| C[Validación en staging y configuración efectiva]
 C --> D[Aplicar cambio acotado en ventana aprobada]
 D --> E{Segunda sesión y retest}
 E -->|Falla| F[Revertir con procedimiento de recuperación]
 E -->|Pasa| G[Registrar y cerrar tras revisión]
```

Prechecks: servicio vs socket, reglas de proveedor y host, rutas y VPN, autenticadores, sudo, dependencia de Nginx y servicios internos, healthchecks. Valida archivo antes de aplicar, diferencia reload y restart; no reiniciar máquina "para ver". Si cambio es política de red, permitir camino de gestión nuevo comprobado antes de retirar antiguo, considerar IPv6, state y reglas persistentes. No abrir acceso indiscriminado; si acceso temporal se habilita por proceso autorizado, plazo y rollback explícitos. En staging prueba consola y restauración desde snapshot/copia con datos ficticios.

Despliegue.py modela gate: sin autorización SIN_AUTORIZACION; sin consola/backup/validación BLOQUEADO; sin canary REQUIERE_CANARIO; retest falla REVERTIR_SEGUN_PLAN; completo ACEPTACION_PENDIENTE_REVISION. No cambia config ni programa rollback real. Se usa para evaluar cuándo detener, no para automatizar cambios. Registro editorial distingue validación de modelo de prueba de VPS.

**Pregunta:** ¿debes cerrar la sesión antigua apenas sshd -t pasa? No. Sintaxis no garantiza nueva auth, red y sudo; prueba segunda sesión de manera autorizada y conserva recuperación.

## Práctica y comprobación

Realiza el [laboratorio 21](laboratorios/21-despliegue.md) con [código original](codigo/despliegue.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R477, R438, R478 en [referencias](../../docs/referencias.md).
