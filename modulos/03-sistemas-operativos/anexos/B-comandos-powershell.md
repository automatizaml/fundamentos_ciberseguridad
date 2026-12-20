# Anexo 03-B — Catálogo Windows y PowerShell

[Volver al módulo](../README.md) · [Linux](A-comandos-linux.md) · [CMD](C-comandos-cmd.md) · [Recetas](D-recetas.md)

Referencia para Windows 11/Windows Server 2022–2025. PowerShell no es CMD y no todas las herramientas existen en todas las ediciones. Windows PowerShell 5.1 usa powershell.exe; PowerShell 7 usa pwsh.exe cuando se instala. Hay diferencias de módulos, parámetros y codificación. Algunos cmdlets de Windows dependen de módulos nativos y no son multiplataforma. Usa Get-Command y Get-Help local; no descargues módulos automáticamente.

**Tipos:** O = observación; L = escritura/creación únicamente en datos sintéticos del laboratorio; C = depende de módulo, permisos o servicio. No eleves privilegios solo porque falle una consulta. Evita publicar nombres de equipo, SIDs, rutas, registros, inventario de servicios o direcciones reales.

## Preparación

En una sesión propia de PowerShell Windows:

```powershell
$d = Join-Path ([System.IO.Path]::GetTempPath()) ('sad-m03-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $d | Out-Null
$ruta = Join-Path $d 'registro.txt'
[System.IO.File]::WriteAllText($ruta, "registro de prueba", [System.Text.UTF8Encoding]::new($false))
```

Se usa ruta única para no sobrescribir archivos ajenos. Los ejemplos de salida a CSV/JSON son locales a esa carpeta. La pestaña preferida de aprendizaje es PowerShell no elevado. En los comandos C con módulos AD, Defender, red o eventos, verifica disponibilidad y contexto; algunas consultas son solo de concepto y no requieren realizarse.

## 1. Fundamentos y ayuda

| Tipo | Comando y ejemplo | Qué aporta / precaución |
|---|---|---|
| O | `$PSVersionTable` | Versiones y edición del motor. |
| O | `Get-Command Get-Process` | Resolución de nombre, tipo y origen. |
| O | `Get-Command -Name Get-Acl -Syntax` | Sintaxis de la herramienta instalada. |
| O | `Get-Help Get-ChildItem -Examples` | Ejemplos en ayuda disponible localmente. |
| O | `Get-Help about_Pipelines` | Fundamento de canalización de objetos. |
| O | `Get-Module` | Módulos cargados. |
| O | `Get-Module -ListAvailable` | Módulos disponibles, sin instalar. |
| O | `Get-Alias ls` | Qué resuelve un alias; no supone sintaxis GNU. |
| O | `Get-Location` | Ubicación actual del proveedor. |
| O | `Get-PSDrive -PSProvider FileSystem` | Unidades visibles de sistema de archivos. |
| O | `Get-Date -Format o` | Hora local ISO 8601 con offset. |
| O | `(Get-Date).ToUniversalTime().ToString('o')` | Hora UTC observada. |
| O | `Get-Culture` | Configuración regional actual. |
| O | `Get-UICulture` | Cultura de UI. |
| O | `Get-ExecutionPolicy -List` | Política reportada por ámbito; no es frontera de seguridad. No modificarla. |
| O | `$PID` | ID de proceso de PowerShell actual. |
| O | `$?` | Estado de éxito de última operación, sujeto a semántica de comandos. |
| O | `$LASTEXITCODE` | Último código de salida de programa nativo ejecutado, no todos los cmdlets. |

## 2. Archivos, objetos y canalización

| Tipo | Comando y ejemplo | Qué aporta / precaución |
|---|---|---|
| O | `Get-Item -LiteralPath $ruta` | Metadatos del objeto; ruta literal evita comodines. |
| O | `Get-ChildItem -LiteralPath $d -Force` | Hijos inmediatos incluidos ocultos; no amplía ACL. |
| O | `Test-Path -LiteralPath $ruta -PathType Leaf` | Existencia de objeto tipo hoja, no garantiza acceso futuro. |
| O | `Resolve-Path -LiteralPath $ruta` | Ruta resuelta visible; no garantiza contra carreras. |
| O | `Split-Path -Path $ruta -Parent` | Directorio de ruta como texto. |
| O | `Join-Path $d 'copia.txt'` | Construye ruta; no crea archivo. |
| O | `Get-Content -LiteralPath $ruta -TotalCount 1` | Primera línea de archivo sintético. |
| O | `Get-Content -LiteralPath $ruta -Tail 1` | Última línea. |
| O | `(Get-Item -LiteralPath $ruta).Length` | Bytes del archivo. |
| O | `Get-Content -LiteralPath $ruta \| Measure-Object -Line -Word` | Número de líneas y palabras observadas; semántica distinta a wc -c. |
| O | `Select-String -LiteralPath $ruta -Pattern 'registro' -SimpleMatch` | Buscar texto literal. |
| O | `Format-Hex -LiteralPath $ruta` | Bytes del archivo sintético; limita tamaño en otros casos. |
| O | `Get-FileHash -LiteralPath $ruta -Algorithm SHA256` | Huella SHA-256; no autentica autor. |
| O | `Get-Item -LiteralPath $ruta \| Get-Member` | Propiedades y métodos del objeto. |
| O | `Get-ChildItem -LiteralPath $d \| Select-Object Name,Length` | Selecciona propiedades. |
| O | `Get-ChildItem -LiteralPath $d \| Where-Object Length -gt 0` | Filtra objetos por longitud. |
| O | `Get-ChildItem -LiteralPath $d \| Sort-Object Length -Descending` | Ordena objetos. |
| O | `Get-ChildItem -LiteralPath $d \| Group-Object Extension` | Agrupa por extensión. |
| O | `Get-ChildItem -LiteralPath $d \| Measure-Object Length -Sum` | Suma de longitudes reportadas, no espacio asignado. |
| O | `Get-Item -LiteralPath $ruta \| Select-Object Name,Length \| ConvertTo-Json` | JSON de propiedades seleccionadas. |
| L | `Get-ChildItem -LiteralPath $d \| Select-Object Name,Length \| Export-Csv -LiteralPath (Join-Path $d 'inventario.csv') -NoTypeInformation` | Exporta datos sintéticos; codificación por versión. |
| O | `Import-Csv -LiteralPath (Join-Path $d 'inventario.csv')` | Lee CSV generado. |
| L | `Copy-Item -LiteralPath $ruta -Destination (Join-Path $d 'copia.txt')` | Copia sintética a nombre controlado. |
| O | `Compare-Object (Get-Content -LiteralPath $ruta) (Get-Content -LiteralPath (Join-Path $d 'copia.txt'))` | Compara líneas, no igualdad exacta de bytes. |
| L | `New-Item -ItemType Directory -Path (Join-Path $d 'sub')` | Nuevo subdirectorio de práctica. |
| L | `Rename-Item -LiteralPath (Join-Path $d 'copia.txt') -NewName 'renombrado.txt'` | Renombra copia del laboratorio. |
| L | `Remove-Item -LiteralPath (Join-Path $d 'renombrado.txt') -WhatIf` | Vista previa; no borra. |
| L | `Remove-Item -LiteralPath (Join-Path $d 'renombrado.txt')` | Elimina solo archivo creado y confirmado, no recursivamente. |

PowerShell transmite objetos por la canalización entre cmdlets. Los ejecutables nativos pueden producir texto; su interacción y codificación dependen de la versión. Emplea Select-Object para preparar datos y Format-Table solo al presentar, no antes de exportarlos.

## 3. Identidad, ACL y estado de protección

| Tipo | Comando y ejemplo | Qué aporta / precaución |
|---|---|---|
| O | `whoami.exe` | Identidad del contexto actual. |
| O | `whoami.exe /user` | SID propio; no publicar. |
| O | `whoami.exe /groups` | Grupos del token y atributos; no equivale a todos los derechos de un objeto. |
| O | `whoami.exe /priv` | Privilegios y estado reportados del token. |
| O | `[System.Security.Principal.WindowsIdentity]::GetCurrent().Name` | Identidad del contexto Windows, no identidad web. |
| C | `Get-LocalUser \| Select-Object Name,Enabled` | Cuentas locales si módulo disponible; en equipo autorizado, proteger salida. |
| C | `Get-LocalGroup \| Select-Object Name` | Grupos locales; nombres pueden localizarse. |
| O | `Get-Acl -LiteralPath $ruta` | Descriptor resumido de archivo sintético. |
| O | `(Get-Acl -LiteralPath $ruta).AreAccessRulesProtected` | Indicio de protección contra herencia de reglas de acceso. |
| O | `(Get-Acl -LiteralPath $ruta).Access \| Select-Object AccessControlType,FileSystemRights,IsInherited` | Tipo/derechos/herencia de ACE, omite identidades. |
| O | `icacls.exe "$ruta"` | ACL de archivo único de prueba; lectura sin switches de cambio. |
| C | `Get-MpComputerStatus \| Select-Object AntivirusEnabled,RealTimeProtectionEnabled` | Estado reportado Defender, si disponible. No deshabilitar. |
| C | `Get-NetFirewallProfile \| Select-Object Name,Enabled` | Perfiles y habilitación, no todas las reglas ni exposición efectiva. |
| C | `Get-BitLockerVolume \| Select-Object MountPoint,ProtectionStatus` | Estado de protección de volumen si disponible y autorizado; no consulta protectores ni claves. |
| C | `Confirm-SecureBootUEFI` | Consulta de Secure Boot en plataformas compatibles con permiso; error no equivale a falso. |

Para ACL real, no usar Set-Acl, cambios con icacls, ni alterar UAC en este módulo. Los modelos de código sirven para razonar sobre el acceso, no para reemplazar AccessCheck.

## 4. Procesos, memoria, almacenamiento

| Tipo | Comando y ejemplo | Qué aporta / precaución |
|---|---|---|
| O | `Get-Process -Id $PID` | Proceso PowerShell propio. |
| O | `Get-Process -Id $PID \| Select-Object Id,ProcessName,CPU,WorkingSet64` | PID, nombre, CPU acumulada y memoria de trabajo. |
| O | `(Get-Process -Id $PID).Threads.Count` | Conteo de hilos al observar. |
| C | `Get-CimInstance Win32_Process -Filter "ProcessId=$PID" \| Select-Object ProcessId,ParentProcessId,ThreadCount` | Relación padre y número de hilos sin argumentos de comando. |
| C | `Get-CimInstance Win32_OperatingSystem \| Select-Object Caption,Version,LastBootUpTime` | Versión y último inicio observados. |
| C | `Get-CimInstance Win32_ComputerSystem \| Select-Object TotalPhysicalMemory,NumberOfLogicalProcessors` | Recursos reportados del entorno. |
| C | `Get-CimInstance Win32_Processor \| Select-Object Name,NumberOfCores,NumberOfLogicalProcessors` | CPU y recursos reportados; quizá virtualizados. |
| C | `Get-Volume \| Select-Object DriveLetter,FileSystem,Size,SizeRemaining` | FS y capacidad, módulo Storage. |
| O | `Get-PSDrive -PSProvider FileSystem \| Select-Object Name,Used,Free` | Unidades de archivos y espacio reportado. |
| C | `Get-Disk \| Select-Object Number,PartitionStyle,Size,OperationalStatus` | Discos observados; no modifica particiones. |
| C | `Get-CimInstance Win32_LogicalDisk -Filter "DriveType=3" \| Select-Object DeviceID,Size,FreeSpace` | Discos lógicos locales. |
| C | `Get-Counter -ListSet * \| Select-Object -First 5 CounterSetName` | Descubrir contadores disponibles; nombres localizados. |

## 5. Servicios, tareas y eventos

| Tipo | Comando y ejemplo | Qué aporta / precaución |
|---|---|---|
| C | `Get-Service -Name EventLog` | Estado del servicio de registros. |
| C | `Get-Service \| Where-Object Status -eq Running \| Select-Object -First 10 Name,Status` | Muestra acotada de servicios activos. |
| C | `Get-Service -Name EventLog -DependentServices` | Servicios que dependen de ese servicio. |
| C | `(Get-Service -Name EventLog).ServicesDependedOn` | Dependencias de servicio. |
| C | `Get-CimInstance Win32_Service -Filter "Name='EventLog'" \| Select-Object Name,State,StartMode,ProcessId` | Estado, arranque y PID reportado. |
| C | `sc.exe query EventLog` | Consulta SCM nativa; no confundir con alias de otras herramientas. |
| C | `sc.exe qc EventLog` | Configuración del servicio; puede incluir ruta/identidad, no publicar. |
| C | `Get-ScheduledTask \| Select-Object -First 10 TaskName,State` | Muestra acotada de tareas; depende de permisos. |
| C | `Get-WinEvent -ListLog System \| Select-Object LogName,RecordCount,IsEnabled` | Estado y recuento del canal. |
| C | `Get-WinEvent -LogName System -MaxEvents 5 \| Select-Object TimeCreated,Id,LevelDisplayName,ProviderName` | Evento acotado sin cuerpo de mensaje. |
| C | `Get-WinEvent -FilterHashtable @{LogName='System'; StartTime=(Get-Date).AddMinutes(-15); Level=2} -MaxEvents 10 \| Select-Object TimeCreated,Id,ProviderName` | Errores recientes según nivel; ausencia no demuestra salud. |
| C | `Get-WinEvent -ListProvider 'Microsoft-Windows-Kernel-General' \| Select-Object Name` | Existencia de proveedor, no su actividad. |
| C | `wevtutil.exe gl System` | Configuración del canal, sin borrarlo ni cambiarlo. |
| C | `auditpol.exe /get /category:*` | Política reportada de auditoría; acceso puede restringirse. |
| C | `Get-TimeZone` | Zona configurada. |
| C | `w32tm.exe /query /status` | Sincronización reportada por servicio; puede fallar según estado. |

## 6. Redes locales y software

| Tipo | Comando y ejemplo | Qué aporta / precaución |
|---|---|---|
| C | `Get-NetAdapter \| Select-Object Name,Status,LinkSpeed` | Adaptadores, estado y velocidad reportada. |
| C | `Get-NetIPConfiguration` | Configuración IP del equipo; salida privada. |
| C | `Get-NetIPAddress -AddressFamily IPv4` | Direcciones IPv4 locales, no pruebas externas. |
| C | `Get-NetRoute -AddressFamily IPv4` | Tabla de rutas local. |
| C | `Get-DnsClientServerAddress -AddressFamily IPv4` | Servidores DNS configurados; no consulta destinos. |
| C | `Get-NetTCPConnection -State Listen \| Select-Object LocalAddress,LocalPort,OwningProcess` | Sockets escuchando, no exposición efectiva. |
| C | `Get-NetUDPEndpoint \| Select-Object LocalAddress,LocalPort,OwningProcess` | Endpoints UDP locales. |
| C | `Get-NetAdapterStatistics \| Select-Object Name,ReceivedBytes,SentBytes` | Contadores acumulados, no tasa instantánea. |
| O | `ipconfig.exe` | Configuración IP reportada, limitación de ámbito. |
| O | `netstat.exe -ano` | Conexiones/listeners y PID visibles; no abre conexiones de prueba. |
| C | `Get-HotFix \| Select-Object -First 10 HotFixID,InstalledOn` | Muestra actualizaciones registradas por clase WMI; no inventario exhaustivo. |
| C | `Get-WindowsOptionalFeature -Online \| Select-Object -First 10 FeatureName,State` | Características del SO, suele requerir permiso; solo consulta. |
| C | `Get-AppxPackage \| Select-Object -First 10 Name,Version` | Apps empaquetadas del contexto, no programas de escritorio completos. |

## 7. Identidad de directorio (referencia, no práctica obligatoria)

Solo en un dominio propio de laboratorio autorizado con módulo ActiveDirectory (RSAT). Las consultas pueden contactar controladores del dominio; no se ejecutan en el curso base, ni en redes externas, ni contra directorios de empresa sin autorización expresa.

| Tipo | Comando y ejemplo | Qué aporta / precaución |
|---|---|---|
| C | `Get-Command Get-ADDomain -ErrorAction SilentlyContinue` | Verifica disponibilidad de la herramienta, no conecta por sí sola al dominio. |
| C | `Get-ADDomain` | Información del dominio del contexto autorizado; salida privada. |
| C | `Get-ADForest` | Información del bosque correspondiente. |
| C | `Get-ADUser -Identity nomina_demo -Properties Enabled \| Select-Object SamAccountName,Enabled` | Consulta de una cuenta ficticia conocida, no enumeración masiva. |
| C | `Get-ADGroup -Identity GG_RRHH_Consulta` | Consulta de un grupo ficticio previamente configurado. |
| C | `Get-ADGroupMember -Identity GG_RRHH_Consulta \| Select-Object Name,ObjectClass` | Solo miembros del grupo ficticio autorizado; no publicar. |
| C | `gpresult.exe /r /scope user` | Resumen de directivas resultantes del usuario; puede incluir información de directorio. |

No se modifican grupos, credenciales, políticas, registro, servicios o logs en este módulo.

## Cierre de la práctica

Si creaste los archivos de ejemplo, elimina cada ruta conocida y después el directorio vacío:

```powershell
foreach ($nombre in 'registro.txt','copia.txt','renombrado.txt','inventario.csv') {
    $p = Join-Path $d $nombre
    if (Test-Path -LiteralPath $p -PathType Leaf) { Remove-Item -LiteralPath $p -ErrorAction Stop }
}
$sub = Join-Path $d 'sub'
if ((Test-Path -LiteralPath $sub -PathType Container) -and
    -not (Get-ChildItem -LiteralPath $sub -Force)) { Remove-Item -LiteralPath $sub }
if ((Test-Path -LiteralPath $d -PathType Container) -and
    -not (Get-ChildItem -LiteralPath $d -Force)) { Remove-Item -LiteralPath $d }
```

No aceptes una solicitud de borrado de contenido inesperado, ni uses -Recurse para limpiar. Referencias R23–R29 y R31–R32 en [fuentes](../../../docs/referencias.md). Los comandos Windows fueron contrastados con documentación primaria, pero **no ejecutados** en esta entrega.
