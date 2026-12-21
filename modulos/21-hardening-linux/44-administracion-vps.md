# 44. Gestión de VPS, red de administración y acceso de emergencia

[Índice](README.md) · [Anterior](43-retencion.md) · [Siguiente](45-firmatraza.md)

Separa el plano público (HTTPS), el administrativo (SSH y consola del proveedor), servicios internos (DB, caché, índice) y el plano de recuperación (backup, claves bajo custodia). No es suficiente cerrar puertos con un firewall: la cuenta cloud podría modificar reglas, recuperar snapshots o acceder al disco. Usa identidades nominativas, MFA resistente al phishing si está disponible, permisos mínimos, inventario y alertas de cambios. La consola de proveedor es una ruta crítica de recuperación, pero un control peligroso si se comparte una contraseña.

En un escenario con Ubuntu en VPS y acceso por Tailscale, la política de la red overlay autoriza identidades/dispositivos y destinos; debe coordinarse con firewall y servicio. No supongas que porque un equipo tiene IP privada está autorizado ni que todas las máquinas del tailnet pueden administrar todo. Limita administración por rol, host e interfaz previstos, revisa expiración y revocación, y prueba cuenta de emergencia. Si la red corporativa bloquea la conectividad del overlay, pide diagnóstico y autorización de TI en lugar de evadir el perímetro. Consola web o acceso desde otra red aprobada son rutas de continuidad, no alternativas ocultas. En staging verifica desde un origen autorizado exactamente las rutas requeridas y confirma el rechazo desde una identidad de prueba no autorizada.

Caso: una VM de Odoo requiere HTTPS público (443) y administración SSH restringida; PostgreSQL no necesita publicarse. El firewall de proveedor y del host son dos capas, Docker puede modificar rutas de packet filtering (módulo 22). IPv6 debe considerarse explícitamente. DNS público, proxy, listener, routing y reglas son elementos distintos. El modelo de red de aula decide sobre trayectorias ficticias, no verifica a ningún proveedor.

## Práctica y comprobación

Realiza el [laboratorio 27](laboratorios/27-red_modelo.md) con [código original](codigo/red_modelo.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R475, R488, R509, R510 en [referencias](../../docs/referencias.md).
