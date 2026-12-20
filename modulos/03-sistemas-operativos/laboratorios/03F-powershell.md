# 03-F — Bitácora mínima con PowerShell en Windows

[Índice](../README.md) · [Teoría](../05-seguridad-windows.md) · [Código](../codigo/diagnostico.ps1) · [Catálogo PowerShell](../anexos/B-comandos-powershell.md)

**Tiempo:** 45–60 min. **Alcance:** VM/estación Windows propia; Windows PowerShell 5.1+ o PowerShell 7 con Get-Acl de Windows y Get-FileHash. No requiere modificar políticas de ejecución ni permisos del sistema. **Estado:** diseño documentado, no ejecutado por el autor técnico de esta entrega. El alumno puede completar o, si no dispone de Windows, resolver 03-C y comparar código.

Desde el módulo, después de revisar el archivo y si la política local permite ejecutar scripts propios:

```powershell
$PSVersionTable.PSVersion
.\codigo\diagnostico.ps1
```

Si la ejecución está bloqueada, no deshabilites la política ni utilices bypass. Usa los comandos interactivos permitidos de [anexo B](../anexos/B-comandos-powershell.md) sobre archivo propio y registra la limitación.

El script genera un GUID para directorio único, escribe con UTF-8 sin BOM y LF explícito y recupera metadatos de Get-Item, ACL mediante Get-Acl, huella y proceso propio Get-Process -Id $PID. Selecciona campos mínimos: cuenta las entradas de acceso, sin exportar SIDs, propietarios, nombres ni reglas completas. try/finally intenta limpiar los objetos conocidos aun si una operación falla. No cambia la ACL ni permite decidir el acceso de otro usuario.

**Resultado esperado, no observado en Windows:** Bytes=19; SHA256=c497df0609817ecb73f17a242e5f39b47940b6507df527de6ce5b1d04f0cfc2e (calculado con la muestra idéntica de Bash), EntradasDACL y PID variables, versión suministrada por el equipo.

## Experimento

En sesión de laboratorio prepara el archivo indicado en el anexo B. Consulta `(Get-Item -LiteralPath $ruta).Length` y `Get-FileHash -LiteralPath $ruta`. Ese ejemplo no contiene LF, por lo que no debe igualar la huella de este script. Registra que agregar o quitar LF cambia contenido binario. Examina `(Get-Acl -LiteralPath $ruta).Access | Select-Object AccessControlType,FileSystemRights,IsInherited` en privado y describe diferencia entre permisos explícitos y heredados. No concedas o deniegues derechos nuevos.

## Desafío

Agrega a una copia del programa una propiedad HoraUTC y comprueba el invariantes de 19 bytes; si no puedes ejecutar PowerShell, explica qué esperas y cómo lo probarías. En Windows ejecuta dos veces y compara versión, longitud, huella y PID. No concluyas seguridad de un número específico de ACE. Si un cmdlet falla por permisos o disponibilidad, informa qué parte no pudo comprobarse. Limpia la carpeta del anexo conforme a instrucciones.

**Evidencia:** salida observada, si existe, versión, diferencias con Bash y límites; no publiques inventario real.
