# Anexo 03-D — Recetas de diagnóstico por problema

[Volver](../README.md) · [Linux](A-comandos-linux.md) · [Windows](B-comandos-powershell.md)

Cada receta empieza por delimitar un equipo propio y una hora de observación. Las consultas son ejemplos de bajo impacto, no autorización para inspeccionar un servidor empresarial. No escanean destinos externos ni cambian políticas. No copies salidas reales de identidad, servicios, IP o eventos al repositorio.

## 1. ¿Qué entorno estoy observando?

Linux: `cat /etc/os-release`, `uname -srm`, `python3 --version`, `date -u`. Windows: `Get-CimInstance Win32_OperatingSystem` con Caption, Version y LastBootUpTime seleccionados, `$PSVersionTable` y hora UTC. Distingue kernel de distribución y tipo de shell. Registra versión y ámbito virtualizado/host si lo conoces. No deduzcas nivel de parches por número de versión solamente.

## 2. El servicio no responde

Primero identifica el servicio autorizado y cómo se comprueba funcionalmente sin datos reales. En Linux systemd: `systemctl is-active` más nombre exacto y `systemctl show` con ActiveState/SubState/MainPID; revisa registros acotados del servicio. En Windows: Get-Service con Name y Get-CimInstance Win32_Service con filtro específico. Compara estado esperado y observado. Puede estar activo pero no sano por dependencia, autorización o agotamiento de recursos; una consulta no prueba el origen. No reinicies automáticamente ni cambies la cuenta de ejecución.

## 3. Un archivo no se puede leer

En Linux observa identidad efectiva (`id`), `stat` del archivo y `namei -l` sobre ruta autorizada; si corresponde, lee ACL. En Windows compara token propio con Get-Acl del archivo conocido. Recuerda permisos de directorio, ACL heredadas, compartición y políticas adicionales. Si trabajas con un servicio, la identidad de tu terminal no es necesariamente la del servicio. Documenta operación exacta y error; no soluciones dando acceso total.

## 4. El disco parece lleno

Linux: `df -h -- "$d"` y `df -i -- "$d"` en el laboratorio, luego `du -sh -- "$d"`. Windows: Get-Volume con Size y SizeRemaining; restringe Get-ChildItem a directorios propios. Distingue inodos y datos, aparentes y asignados, montajes y cuotas. No borres logs, respaldos ni archivos desconocidos. Revisa retención y aumento de capacidad con el responsable.

## 5. Un proceso termina con error

Ejecuta únicamente el hijo de 03-A. Registra salida normal 0, error didáctico 7 y timeout. Un código no exitoso exige consultar su contrato; no prueba compromiso. Si un servicio real falló, primero consulta estado y eventos; no termines procesos arbitrarios. Conserva hora y contexto; PID puede reutilizarse.

## 6. ¿Qué está escuchando localmente?

Linux: ss -ltn y ss -lun. Windows: Get-NetTCPConnection -State Listen y Get-NetUDPEndpoint; seleccionar LocalAddress, LocalPort y OwningProcess. La observación es local: 0.0.0.0 o :: no prueba acceso externo; el firewall, routing, NAT y otros controles cuentan. No realices conexiones ni escaneos para probar servicios sin reglas de alcance.

## 7. Comparar archivos y comprobar evidencia

Genera los datos ficticios de 03-E/03-F. Usa sha256sum o Get-FileHash, registra bytes y compara con el valor esperado. Si difieren, revisa codificación y terminaciones de línea. Si el valor esperado no está protegido, el hash no autentica a su creador. La huella de backup no garantiza que la restauración funcione.

## Plantilla de bitácora

| Campo | Ejemplo ficticio |
|---|---|
| Alcance | VM SAD laboratorio, archivo de prueba |
| Hora | UTC, con fuente y versión |
| Pregunta | ¿Puede el grupo leer según bits tradicionales? |
| Comando o programa | permisos_posix.py |
| Esperado | grupo r=true, w=false |
| Observado | salida del modelo |
| Limitación | no evalúa ACL, directorio padre o política MAC |
| Decisión | complementar con evidencia de ruta antes de modificar |

No reportes un éxito sin evidencia, ni «desactivado» si no pudiste observarlo. No ejecutes el anexo como un script automático.
