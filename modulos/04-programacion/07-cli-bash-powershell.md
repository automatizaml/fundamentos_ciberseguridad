# 4.7 — CLI, Bash, PowerShell y automatización defensiva

[Índice](README.md) · [Anterior](06-sockets.md) · [Siguiente](08-pruebas.md)

**Objetivo:** definir una herramienta de línea de comandos cuyo resultado pueda usar otra herramienta sin interpretar código de entrada ni ocultar fallos.

## Separar lógica de orquestación

Una CLI recibe argumentos definidos, valida opciones, llama funciones de dominio y comunica resultados. argparse genera ayuda y rechaza valores fuera del contrato. Para nuestro analizador, --muestra admite limpio/mixto y --umbral enteros 1–100. No se acepta un path, comando o URL arbitrario. El reporte JSON va a stdout para que un consumidor pueda leerlo; los diagnósticos del wrapper van a stderr.

| Código | Significado exclusivo de la herramienta |
|---:|---|
| 0 | Muestra interpretable, errores debajo del umbral |
| 1 | Alerta por conteo de errores >= umbral |
| 2 | Argumentos incorrectos (argparse / wrapper) |
| 3 | Muestra inválida o parcial (rechazos o error de lectura) |

Códigos diferentes en otras aplicaciones pueden tener otros significados. El retorno 1 no prueba un incidente; es el resultado de una regla didáctica. El retorno 3 tiene precedencia si hay rechazos, aun si alerta es True. El JSON parcial muestra conteos de válidos; no debe interpretarse como informe completo.

## Bash

Bash interpreta texto y realiza expansión de variables, globbing, división de palabras y redirecciones. Por eso se citan argumentos: `"$ruta"`, no $ruta sin comillas. Los arrays permiten construir argumentos separados. Evita eval y construir comandos como cadenas a partir de valores de entrada. En Python, subprocess.run con lista de argumentos y shell=False evita el intérprete de shell, pero no reemplaza validar opciones que el programa llamado interpreta.

set -euo pipefail ayuda a expresar ciertas condiciones de error. Tiene excepciones por contexto: una condición de if puede gestionar deliberadamente estados no cero, por ejemplo código 1 de nuestro análisis. Captura el estado inmediatamente. En Bash stdout y stderr son flujos separados; un pipeline convencional puede perder el estado de comandos intermedios si no se considera pipefail y los códigos individuales.

```bash
if python3 codigo/analizador.py --muestra limpio --umbral 3; then
    codigo=0
else
    codigo=$?
fi
printf 'Código: %s\n' "$codigo" >&2
```

El wrapper del laboratorio obtiene el directorio del script, limita nombre de muestra y pasa umbral como argumento individual. No se cambian permisos ni se programan tareas reales.

## PowerShell

PowerShell transmite objetos entre cmdlets y tiene reglas distintas cuando llama ejecutables nativos. Para binarios externos, $LASTEXITCODE representa retorno del último programa nativo ejecutado; $? expresa éxito de última operación según semántica. Captura $LASTEXITCODE inmediatamente después del llamado. En versiones modernas, el tratamiento de códigos nativos como errores puede configurarse; el wrapper local contempla esa preferencia para preservar el contrato. Los errores no terminantes y terminantes de cmdlets se gestionan según ErrorAction/try/catch.

```powershell
& python .\codigo\analizador.py --muestra limpio --umbral 3
$codigo = $LASTEXITCODE
"Retorno: $codigo"
```

No uses Invoke-Expression para interpretar datos. Ejecuta únicamente scripts revisados cuando la política local lo permita; nunca desactives controles para correr un laboratorio. PowerShell no se ejecutó en el host técnico; se presenta como ejercicio opcional.

## Automatización segura

Una tarea programada se ejecuta bajo una identidad, directorio, entorno y tiempo que pueden diferir de una sesión interactiva. Antes de programarla, define alcance, entrada exacta, retorno, observabilidad, concurrencia, manejo de errores y rollback. Automatizar alertas puede reducir trabajo manual, pero falsa positividad y calidad de datos deben medirse. Una alerta no debe desencadenar automáticamente borrado, aislamiento ni cambios sobre servicios aquí.

Una política de reintentos debe distinguir error temporal de dato inválido. Reintentar una lectura de muestra inválida sin cambiarla suele producir el mismo resultado. Si la operación escribe o envía algo, puede causar duplicados. Diseña primero comportamiento idempotente y supervisión.

**Práctica:** [04-F](laboratorios/04F-automatizacion.md) y [catálogo Bash/PowerShell](anexos/C-shell.md). Identifica qué significa retorno 3, y por qué no debe convertirse en éxito.

**Fuentes:** R22, R37, R42 y R43.
