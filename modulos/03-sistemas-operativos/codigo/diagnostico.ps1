# Para Windows PowerShell 5.1+ / PowerShell 7 en Windows.
# Solo un archivo sintético y los metadatos del proceso propio.
$ErrorActionPreference = 'Stop'
$directorio = Join-Path ([System.IO.Path]::GetTempPath()) ('sad-m03-' + [guid]::NewGuid().ToString('N'))
$ruta = Join-Path $directorio 'registro.txt'
New-Item -ItemType Directory -Path $directorio | Out-Null
try {
    # UTF-8 sin BOM y LF explícito para comparar el mismo contenido con Bash.
    [System.IO.File]::WriteAllText($ruta, "registro de prueba`n", [System.Text.UTF8Encoding]::new($false))
    $archivo = Get-Item -LiteralPath $ruta
    $acl = Get-Acl -LiteralPath $ruta
    $propio = Get-Process -Id $PID
    [pscustomobject]@{
        Bytes = $archivo.Length
        SHA256 = (Get-FileHash -LiteralPath $ruta -Algorithm SHA256).Hash.ToLowerInvariant()
        EntradasDACL = @($acl.Access).Count
        PIDPropio = $propio.Id
        VersionPowerShell = $PSVersionTable.PSVersion.ToString()
    } | ConvertTo-Json
}
finally {
    if (Test-Path -LiteralPath $ruta) { Remove-Item -LiteralPath $ruta -ErrorAction Stop }
    Remove-Item -LiteralPath $directorio -ErrorAction Stop
}
