# Anexo 03-C — CMD, herramientas nativas y equivalencias

[Volver](../README.md) · [PowerShell](B-comandos-powershell.md)

CMD (cmd.exe) interpreta comandos de texto con sintaxis propia. En PowerShell usa la extensión .exe para herramientas nativas cuando haya colisiones de alias. No confundir variables %VAR% (CMD) con $env:VAR (PowerShell) ni el pipe de texto con flujo de objetos. Para ayuda nativa usa comando /? (si lo admite).

**O**: observación; **C**: depende de entorno/permisos; **L**: trabajo con archivo temporal propio. No ejecutes comandos sobre rutas de producción ni envíes salidas privadas al repositorio. En CMD, crea un directorio con nombre único y verifica que sea nuevo (si mkdir falla, elige otro nombre y no continúes):

```bat
set "D=%TEMP%\sad-m03-%RANDOM%-%RANDOM%"
mkdir "%D%"
```

Solo después de que mkdir tenga éxito, crea el archivo de práctica:

```bat
set "F=%D%\registro.txt"
echo registro de prueba>"%F%"
```

El comando echo produce el salto de línea de CMD; no asumas que los bytes son idénticos a otros laboratorios.

| Tipo | Ejemplo CMD | Función |
|---|---|---|
| O | `ver` | Versión visible de Windows. |
| O | `help dir` | Ayuda del comando interno. |
| O | `where python` | Ubicaciones de ejecutables según búsqueda local. |
| O | `cd` | Directorio actual. |
| O | `dir /a "%D%"` | Lista incluyendo ocultos en carpeta propia. |
| O | `tree "%D%" /f` | Árbol de carpeta propia. |
| O | `type "%F%"` | Muestra archivo sintético. |
| O | `findstr /n /l /c:"registro" "%F%"` | Coincidencia literal con número de línea. |
| L | `copy "%F%" "%D%\copia.txt"` | Copia archivo sintético. |
| O | `fc /b "%F%" "%D%\copia.txt"` | Compara bytes tras copiar. |
| L | `ren "%D%\copia.txt" "renombrado.txt"` | Renombra copia. |
| L | `del "%D%\renombrado.txt"` | Elimina la copia específica. |
| O | `certutil -hashfile "%F%" SHA256` | Calcula huella local de archivo. |
| O | `whoami /user` | SID de identidad activa. |
| O | `whoami /groups` | Grupos del token. |
| O | `whoami /priv` | Privilegios del token. |
| O | `icacls "%F%"` | Consulta ACL de archivo. |
| O | `attrib "%F%"` | Atributos de archivo; no ACL. |
| O | `tasklist /v` | Procesos visibles con detalles que pueden ser sensibles; solo equipo de ensayo. |
| O | `tasklist /svc` | Servicios asociados a procesos, según permisos. |
| C | `sc query EventLog` | Estado servicio EventLog; no modifica. |
| C | `sc qc EventLog` | Configuración de servicio; puede incluir rutas privadas. |
| C | `wevtutil el` | Enumera nombres de canales. |
| C | `wevtutil gl System` | Consulta configuración del canal. |
| C | `wevtutil qe System /c:3 /rd:true /f:text` | Lee hasta tres eventos recientes; puede incluir datos sensibles. |
| C | `auditpol /get /category:*` | Consulta política de auditoría. |
| O | `ipconfig` | Direcciones y configuración propia. |
| O | `route print -4` | Rutas IPv4 del equipo. |
| O | `netstat -ano` | Sockets y PID reportados localmente. |
| C | `schtasks /query /fo LIST` | Tareas visibles; puede revelar nombres de organización, no publicar. |
| C | `gpresult /r /scope user` | Resumen de políticas resultantes. |
| C | `w32tm /query /status` | Estado de sincronización del reloj. |
| O | `echo %ERRORLEVEL%` | Estado retornado por programa precedente en CMD; úsalo en línea separada. |

Cierre: después de confirmar el valor de D y F, elimina el archivo de práctica y cualquier copia conocida con del, luego `rmdir "%D%"` solo si el directorio está vacío. No uses /s ni /q para limpiar sin inspección.

## Tabla de equivalencias conceptuales

| Tarea | Linux/Bash | PowerShell | CMD |
|---|---|---|---|
| Directorio actual | pwd | Get-Location | cd |
| Listar carpeta | ls | Get-ChildItem | dir |
| Leer archivo | cat | Get-Content | type |
| Buscar texto literal | grep -F | Select-String -SimpleMatch | findstr /l |
| Tamaño/atributos | stat | Get-Item | dir /a |
| Hash | sha256sum | Get-FileHash | certutil -hashfile |
| Identidad | id | whoami.exe /user | whoami /user |
| Control de acceso | ls -l, getfacl | Get-Acl | icacls |
| Procesos | ps | Get-Process | tasklist |
| Servicios | systemctl | Get-Service | sc query |
| Logs | journalctl | Get-WinEvent | wevtutil qe |
| Puertos locales | ss | Get-NetTCPConnection | netstat |
| Rutas | ip route | Get-NetRoute | route print |
| Hora | date -u | Get-Date (convertir UTC) | w32tm /query /status (estado, no formato UTC) |

Las filas son analogías por objetivo, no equivalencias exactas de campos, modelos de acceso o privilegios. Referencia R32 en [fuentes](../../../docs/referencias.md). Ejemplos Windows/CMD no ejecutados en esta entrega.
