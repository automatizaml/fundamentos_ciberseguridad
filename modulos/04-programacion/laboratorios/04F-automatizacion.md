# 04-F — CLI y scripts de orquestación

[Índice](../README.md) · [Teoría](../07-cli-bash-powershell.md) · [CLI](../codigo/analizador.py) · [Bash](../codigo/ejecutar_revision.sh) · [PowerShell](../codigo/ejecutar_revision.ps1)

**Tiempo:** 75–100 min. **Alcance:** dos muestras fijas, sin cambios del host ni red. No se programan tareas reales.

## 1. Contrato CLI

```bash
python3 codigo/analizador.py --help
python3 codigo/analizador.py --muestra limpio --umbral 4
echo "$?"
python3 codigo/analizador.py --muestra limpio --umbral 3
echo "$?"
python3 codigo/analizador.py --muestra mixto --umbral 3
echo "$?"
python3 codigo/analizador.py --muestra desconocida
echo "$?"
```

Resultado de códigos: 0, 1, 3, 2. La ayuda enumera opciones; el parser limita nombre y umbral. Hay tres errores observados en ambas muestras, pero dos registros inválidos en mixto. Código 3 tiene precedencia y el JSON todavía muestra cobertura parcial, no afirma que el servicio esté seguro o inseguro.

## 2. Bash

```bash
bash -n codigo/ejecutar_revision.sh
bash codigo/ejecutar_revision.sh limpio 4
echo "$?"
bash codigo/ejecutar_revision.sh limpio 2
echo "$?"
bash codigo/ejecutar_revision.sh mixto 2
echo "$?"
```

Se observaron 0,1,3. La posición de script se resuelve mediante BASH_SOURCE y dirname; los datos se restringen a limpio/mixto, y umbral se pasa entre comillas al analizador que lo valida. stdout es JSON y stderr reporta significado. Revisa el if: permite registrar estado no cero sin abortar antes. No ejecuta strings arbitrarios.

Para separar reportes en tu carpeta temporal, usa el siguiente ensayo (Bash GNU, solo archivos propios):

```bash
d="$(mktemp -d)"
if bash codigo/ejecutar_revision.sh mixto 2 > "$d/salida.json" 2> "$d/estado.txt"; then
    estado=0
else
    estado=$?
fi
printf 'Retorno: %s\n' "$estado"
python3 -m json.tool "$d/salida.json"
cat -- "$d/estado.txt"
rm -- "$d/salida.json" "$d/estado.txt"
rmdir -- "$d"
unset d
```

## 3. PowerShell (opcional, no probado en Windows)

Revisa el archivo, confirma Python resoluble como python y política de ejecución local. Desde el módulo en Windows, si scripts propios están permitidos:

```powershell
Get-Command python
.\codigo\ejecutar_revision.ps1 -Muestra limpio -Umbral 4
$LASTEXITCODE
.\codigo\ejecutar_revision.ps1 -Muestra mixto -Umbral 2
$LASTEXITCODE
```

Resultados esperados 0 y 3; se verificó lógica Python subyacente en Linux, no wrapper PowerShell. Si el script está bloqueado, no modifiques política: ejecuta únicamente CLI Python interactiva, registra la limitación. switch comunica estados, try/catch informa fallo al invocar. No confundir $LASTEXITCODE con $?. Ejecuta en sesión de laboratorio (el script usa exit para propagar retorno; no lo cargues mediante dot-sourcing).

## Desafío

Diseña una tabla de acción: código 0 guardar reporte, 1 revisión humana de regla, 2 corregir argumentos, 3 revisar calidad de datos. Simula acciones exclusivamente con mensajes; no detengas servicios ni borres datos. Prueba umbral igual a 3, 4 y 0. Describe qué pasaría con un reintento sobre igual muestra y cómo evitar duplicados si luego agregas notificaciones.

**Evidencia:** tabla de retornos y salida JSON, separación de stdout/stderr y límite de plataforma. Consulta [anexo C](../anexos/C-shell.md).
