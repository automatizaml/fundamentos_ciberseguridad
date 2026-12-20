# Laboratorio 01-B — Verificar integridad de un documento con SHA-256

[Inicio del módulo](../README.md) · [Evaluación](../evaluacion.md)

**Duración estimada:** 60–90 minutos. **Alcance:** archivos locales de prueba. No necesita Internet, permisos administrativos ni dependencias externas.

## Objetivos

- Calcular y comparar resúmenes SHA-256 de un archivo.
- Demostrar que un cambio de contenido modifica el resumen observado.
- Interpretar limitaciones de la comparación.
- Verificar automáticamente el comportamiento de un programa con pruebas.

## Requisitos y arquitectura

Python 3.10+ y un terminal. El script usa la biblioteca estándar. Asegúrate de encontrarte dentro del directorio del módulo `modulos/01-fundamentos`, que contiene las carpetas codigo, datos y tests.

El origen es [documento.txt](../datos/documento.txt); la copia de trabajo será un archivo temporal dentro de resultados/, fuera del control de versiones. El valor de referencia se obtiene del origen y se conserva sin modificarlo durante la prueba.

## Paso 1 — Comprobar versión

Linux/macOS:

```bash
python3 --version
```

Windows (PowerShell):

```powershell
py -3 --version
```

La prueba ha sido ejecutada en Linux con Python 3.12.16. Las instrucciones Windows y macOS se ofrecen como alternativas; no se han ejecutado en todos los sistemas operativos.

## Paso 2 — Preparar y calcular el resumen

Linux/macOS:

```bash
mkdir -p resultados
cp datos/documento.txt resultados/documento.txt
python3 codigo/integridad.py datos/documento.txt
python3 codigo/integridad.py resultados/documento.txt
```

Windows:

```powershell
New-Item -ItemType Directory -Force resultados | Out-Null
Copy-Item datos/documento.txt resultados/documento.txt
py -3 codigo/integridad.py datos/documento.txt
py -3 codigo/integridad.py resultados/documento.txt
```

Ambos resúmenes deben coincidir. Cada uno consta de 64 caracteres hexadecimales. Copia el resumen del original para comparar. La cifra exacta puede variar entre entornos si el contenido en bytes cambió por conversiones CRLF/LF u otras codificaciones; se compara la copia con el original de tu entorno.

## Paso 3 — Primera verificación

Linux/macOS:

```bash
esperado=$(python3 codigo/integridad.py datos/documento.txt)
python3 codigo/integridad.py resultados/documento.txt --esperado "$esperado"
echo $?
```

Windows:

```powershell
$esperado = py -3 codigo/integridad.py datos/documento.txt
py -3 codigo/integridad.py resultados/documento.txt --esperado $esperado
$LASTEXITCODE
```

Esperado: resumen, mensaje COINCIDE y salida 0. El script no firma, modifica ni cifra el documento.

## Paso 4 — Cambio inocuo

Modifica únicamente resultados/documento.txt con un editor de texto: cambia 1000 a 1001 y guarda. El archivo original y la variable de referencia deben conservarse. Vuelve a ejecutar la comparación del paso 3, pero sin regenerar la variable esperado.

Esperado: nuevo resumen, NO COINCIDE y salida 1. Si el resultado coincide, comprueba que editaste la copia correcta, guardaste el documento y no recalculaste el resumen a partir de la copia alterada.

El código define el estado de salida 2 para errores o formatos inválidos, distinto de una diferencia de integridad. En un proceso automatizado, esa distinción permite decidir si se pudo comprobar el archivo o ni siquiera se completó la lectura.

## Paso 5 — Recuperación

Repite la copia del paso 2 sin tocar el original. Repite la verificación sin regenerar esperado. Resultado previsto: COINCIDE. Esta secuencia demuestra una restauración de un archivo de prueba, no de un sistema empresarial completo.

## Paso 6 — Revisar el mecanismo

Abre [integridad.py](../codigo/integridad.py).

- El modo rb abre el archivo en binario: el hash usa bytes y no interpreta caracteres. Una representación de texto diferente tiene bytes distintos.
- El bucle lee bloques de 65.536 bytes y actualiza el estado del resumen. Así el uso de memoria para lectura se mantiene acotado incluso si aumenta el tamaño del archivo.
- hexdigest() representa el resumen como texto hexadecimal.
- La entrada esperada se comprueba antes de compararla. compare_digest se usa para comparar valores de longitud conocida; el valor hash aquí no es un secreto.
- El programa distingue coincidencia, diferencia y fallo mediante códigos 0, 1 y 2.

La salida 0 sin --esperado significa únicamente que se pudo obtener el resumen, no que se verificó la integridad.

## Paso 7 — Ejecutar pruebas

Desde la raíz del módulo:

```bash
python3 -m unittest discover -s tests -v
```

En Windows:

```powershell
py -3 -m unittest discover -s tests -v
```

Esperado: siete pruebas correctas. Las pruebas incluyen un vector conocido, archivo vacío, cambio de un byte, formatos, error de lectura y códigos de terminación del CLI.

## Evidencias e interpretación

Conserva dos resúmenes iniciales, comparación de la copia modificada, recuperación y salida de unittest. Registra fecha y versión. Responde:
1. ¿Qué ocurrió con los bytes?
2. ¿Qué pasaría si alguien alterara la referencia además del documento?
3. ¿Qué propiedad relacionada con la identidad no demuestra el hash?
4. ¿Por qué "NO COINCIDE" no demuestra la causa del cambio?

La práctica puede demostrar detección de cambios contra una referencia confiable; no prueba autoría, origen ni exactitud semántica. El módulo 10 profundizará sobre integridad autenticada y el 12 sobre firmas.

**Fuente:** [R05](../../../docs/referencias.md).
