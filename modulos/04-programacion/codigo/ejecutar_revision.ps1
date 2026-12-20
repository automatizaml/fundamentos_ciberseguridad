# Requiere PowerShell 7 o Windows PowerShell 5.1 con Python instalado como python.
# Ejecuta solo las muestras incluidas. No cambia políticas ni escribe en disco.
param(
    [ValidateSet('limpio','mixto')][string]$Muestra = 'limpio',
    [ValidateRange(1,100)][int]$Umbral = 2
)
$ErrorActionPreference = 'Stop'
$ruta = Join-Path $PSScriptRoot 'analizador.py'
# En PowerShell 7 con tratamiento de errores nativos activado, conservar el contrato de códigos.
if (Test-Path variable:PSNativeCommandUseErrorActionPreference) {
    $PSNativeCommandUseErrorActionPreference = $false
}
try {
    & python $ruta --muestra $Muestra --umbral $Umbral
    $codigo = $LASTEXITCODE
}
catch {
    [Console]::Error.WriteLine('No se pudo ejecutar Python')
    exit 2
}
switch ($codigo) {
    0 { [Console]::Error.WriteLine('Sin alerta según regla') }
    1 { [Console]::Error.WriteLine('Alerta didáctica: revisar') }
    3 { [Console]::Error.WriteLine('Muestra no válida o incompleta') }
    default { [Console]::Error.WriteLine("Error de ejecución o argumentos ($codigo)") }
}
exit $codigo
