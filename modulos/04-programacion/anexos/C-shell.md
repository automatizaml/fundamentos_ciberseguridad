# Anexo 04-C — Bash y PowerShell para automatizar

[Índice](../README.md) · [Teoría](../07-cli-bash-powershell.md) · [Catálogos SO módulo 03](../../03-sistemas-operativos/README.md)

Complemento de los catálogos de administración del módulo 03: ahora interesa sintaxis de programación, argumentos, pipelines y control de retorno. No ejecutar en servidores reales, no montar tareas programadas ni interpretar texto como código. Los ejemplos presuponen Bash GNU o Windows PowerShell 5.1/7; PowerShell no se ejecutó en este módulo.

**E**: expresión o consulta; **L**: modifica solo archivo temporal o variable de sesión dentro del ensayo; **C**: requiere herramienta/entorno propio. No ejecutar tablas de una vez.

## Bash

| Tipo | Ejemplo | Qué demuestra |
|---|---|---|
| E | `printf '%s\n' "SAD demo"` | Formato fijo, datos separados |
| L | `valor='AS-001'` | asignación sin espacios |
| E | `printf '%s\n' "$valor"` | expansión entre comillas |
| E | `printf '%s\n' "${valor:-desconocido}"` | valor alternativo si unset/vacío |
| E | `printf '%s\n' "${#valor}"` | longitud según Bash/localización |
| E | `[[ "$valor" == AS-* ]]` | comparación con patrón, no regex |
| E | `[[ "$valor" =~ ^AS-[0-9]{3}$ ]]` | regex Bash (expresión sin comillas) |
| E | `[[ -n "$valor" ]]` | no vacío, no validación semántica |
| E | `[[ -z "" ]]` | vacío |
| E | `if [[ "$valor" == AS-001 ]]; then echo conocido; fi` | condición simple |
| E | `case "$valor" in AS-001) echo conocido;; *) echo otro;; esac` | selección por patrón |
| L | `n=0; for x in A B C; do n=$((n+1)); done` | bucle y aritmética sobre variable |
| E | `echo "$n"` | 3 tras ejemplo anterior |
| E | `for i in 1 2 3; do printf '%s\n' "$i"; done` | iteración acotada |
| L | `a=(portal-demo backup-demo)` | array de argumentos |
| E | `printf '%s\n' "${a[@]}"` | un argumento por elemento |
| E | `printf '%s\n' "${#a[@]}"` | cantidad elementos |
| E | `false; printf '%s\n' "$?"` | estado 1 en sesión sin errexit; no hacerlo con set -e |
| E | `if false; then echo ok; else echo no; fi` | rama no exitosa controlada |
| E | `printf 'OK\nERROR\n' \| grep -cF ERROR` | conteo de líneas coincidentes |
| E | `printf '%s\n' "$(printf 'SAD')"` | sustitución de comando fijo |
| E | `printf '%s\n' "dato" >&2` | stderr |
| L | `set -euo pipefail` | control de errores en script/shell de ensayo, tiene excepciones |
| E | `set -o` | opciones shell |
| C | `bash -n codigo/ejecutar_revision.sh` | comprobación de sintaxis, no corrección funcional |
| C | `bash codigo/ejecutar_revision.sh limpio 4` | retorna 0 |
| C | `bash codigo/ejecutar_revision.sh limpio 3` | retorna 1 (alerta didáctica) |
| C | `bash codigo/ejecutar_revision.sh mixto 2` | retorna 3, datos parciales |
| C | `python3 codigo/analizador.py --help` | contrato CLI |
| C | `command -v python3` | resolución del intérprete |
| C | `python3 -m unittest discover -s tests -v` | suite local |

No uses eval, xargs con cadenas no confiables ni comandos cuyo significado dependa de globs inesperados. Cita argumentos. En un script, getopt/getopts o argparse permiten delimitar argumentos; aquí CLI Python concentra la lógica. Revisa el [script Bash](../codigo/ejecutar_revision.sh).

## PowerShell

| Tipo | Ejemplo | Qué demuestra |
|---|---|---|
| L | `$valor='AS-001'` | variable de sesión |
| E | `$valor.Length` | longitud de cadena |
| E | `$valor -eq 'AS-001'` | comparación (por defecto insensible a mayúsculas) |
| E | `$valor -ceq 'as-001'` | False, comparación sensible |
| E | `$valor -like 'AS-*'` | comodín |
| E | `$valor -match '^AS-[0-9]{3}$'` | regex .NET; -match puede actualizar $Matches |
| E | `$null -eq $valor` | comprobación de ausencia |
| E | `if ($valor -eq 'AS-001') { 'conocido' } else { 'otro' }` | condición |
| E | `foreach ($x in 1,2,3) { $x }` | iteración acotada |
| L | `$a = @('portal-demo','backup-demo')` | array |
| E | `$a.Count` | 2 |
| E | `$a -contains 'portal-demo'` | pertenencia |
| E | `$a \| Where-Object { $_ -like 'portal*' }` | filtrado |
| L | `$h = @{ servicio='portal-demo'; estado='OK' }` | hashtable |
| E | `$h['estado']` | acceso por clave |
| L | `$obj = [pscustomobject]@{Id='AS-001';Estado='OK'}` | objeto explícito |
| E | `$obj \| Select-Object Id,Estado` | selección de propiedades |
| E | `$obj \| ConvertTo-Json` | serialización |
| E | `'{"estado":"OK"}' \| ConvertFrom-Json` | objeto a partir de JSON válido |
| E | `@("OK","OK","ERROR") \| Group-Object` | conteo por grupo |
| E | `@("B","A") \| Sort-Object` | ordenación |
| E | `@(1,2,3) \| Measure-Object -Sum` | suma de números |
| E | `[Console]::Error.WriteLine('mensaje')` | stderr de proceso de consola |
| E | `Get-Command python` | resolución de un ejecutable |
| C | `& python .\codigo\analizador.py --muestra limpio --umbral 4` | ejecutable fijo con argumentos |
| C | `$LASTEXITCODE` | estado del binario anterior, capturar inmediatamente |
| C | `$PSVersionTable.PSVersion` | versión |
| C | `Get-Help about_Try_Catch_Finally` | ayuda local sobre excepciones |
| C | `.\codigo\ejecutar_revision.ps1 -Muestra limpio -Umbral 4` | retorno esperado 0 si política permite scripts propios |
| C | `.\codigo\ejecutar_revision.ps1 -Muestra mixto -Umbral 2` | retorno esperado 3 |

No uses Invoke-Expression, no desactives ExecutionPolicy/UAC o controles para aprender. Los ejemplos no se ejecutaron en Windows. Véanse referencias R42 y R43 y [catálogo Windows](../../03-sistemas-operativos/anexos/B-comandos-powershell.md).

## Equivalencias de programación

| Concepto | Bash | PowerShell |
|---|---|---|
| Variable | valor=texto | $valor='texto' |
| Array | a=(x y) | $a=@('x','y') |
| Iterar | for ...; do ...; done | foreach (...) {...} |
| Salida JSON | Python CLI emite texto JSON | ConvertTo-Json / consumo ConvertFrom-Json |
| Estado nativo | $? | $LASTEXITCODE |
| Argumentos separados | "$ruta" "$valor" | & ejecutable $ruta $valor |
| Error estándar | >&2 | Console.Error |
| Errores | if, estado, pipefail | try/catch, ErrorAction, estado nativo |

No son equivalencias exactas. El lenguaje del wrapper no sustituye validación de entradas.
