# 4.2 — Flujo, funciones, excepciones y límites

[Índice](README.md) · [Anterior](01-python-y-datos.md) · [Siguiente](03-expresiones-regulares.md)

**Objetivo:** construir una función que no mezcle validación, lógica y efectos; declarar y verificar su comportamiento ante errores.

## Control de flujo

Un programa secuencial ejecuta instrucciones; if/elif/else decide caminos; for itera colecciones; while repite mientras una condición se cumple. Los bucles sin límite o sin avance pueden consumir CPU y bloquear una tarea. Define una condición de terminación y, si es razonable, un presupuesto de registros, bytes o tiempo.

```python
criticidades = [2, 5, 4, 1]
altas = [n for n in criticidades if n >= 4]
print(altas)
```

Una comprensión es una forma compacta de construir colección; una iteración explícita puede ser más legible si debes manejar rechazos. Un diccionario permite conteos por servicio; Counter aporta esa operación. Una lista crea datos en memoria; un iterador permite procesar gradualmente. Aun leyendo por líneas, una sola línea enorme puede ser costosa: impón límites pertinentes antes de acumular datos.

## Funciones y contratos

La firma representa entradas; su resultado debe describirse. Por ejemplo, un cálculo de umbral debe declarar si la comparación es > o >=, qué tipos acepta y qué ocurre si no hay eventos.

```python
def supera_umbral(errores: int, umbral: int) -> bool:
    if type(errores) is not int or errores < 0:
        raise ValueError("conteo inválido")
    if type(umbral) is not int or umbral < 1:
        raise ValueError("umbral inválido")
    return errores >= umbral
```

Esta función es predecible: no lee archivos, no modifica el sistema. Una prueba puede pasar valores de límites sin preparar entorno. Separa funciones puras de aquellas que abren archivos, llaman al SO o producen reportes; un I/O tiene fallos adicionales.

## Excepciones y códigos de salida

Una excepción interrumpe el camino normal y puede manejarse con try/except. Un ValueError representa un valor contrario al contrato; OSError puede representar fallos en E/S o recursos del sistema; un TimeoutError (o excepción específica de biblioteca) expresa un límite. No uses except amplio para convertir cualquier error en True; si un dato no pudo comprobarse, el resultado debe indicarlo.

```python
for texto in ["12", "x", "3"]:
    try:
        numero = int(texto)
    except ValueError:
        print("rechazado")
    else:
        print("aceptado", numero)
```

El bloque else solo se ejecuta si try no lanzó excepción. finally permite limpieza en caminos de salida ordinarios y excepcional; no garantiza ejecución ante todos los fallos abruptos del proceso. Los gestores de contexto (with) gestionan recursos según su contrato, por ejemplo cierran archivos y sockets.

```python
from tempfile import TemporaryDirectory
from pathlib import Path
with TemporaryDirectory() as d:
    p = Path(d) / "ejemplo.txt"
    p.write_text("datos ficticios", encoding="utf-8")
    with p.open(encoding="utf-8") as f:
        print(f.read())
```

El programa no debe utilizar rutas reales para demostrar una propiedad de archivos. TemporaryDirectory ayuda a crear y limpiar un directorio de ensayo, no a proteger frente a actores hostiles en otro proceso configurado incorrectamente.

## Módulos

Un módulo Python reúne nombres. Importarlo ejecuta el código de nivel superior; las operaciones de demostración deben quedar bajo `if __name__ == "__main__":`, evitando efectos al importar para pruebas. Nuestro lector CSV importa la función validar de inventario.py, reutilizando el contrato de tipo e identificador. La CLI importa el lector de eventos para concentrar decisiones.

La salida de una CLI tiene un contrato: stdout para resultado machine-readable, stderr para diagnóstico, estado numérico para control del orquestador. Un código 1 de nuestro analizador significa alerta de la regla, no un fallo interno; 3 significa dato no interpretable (tiene precedencia). Un servicio que solo registra «ok» al terminar podría ocultar una operación parcial.

## Errores comunes

- Tratar False como «no hay dato».
- Capturar cualquier excepción y seguir sin reportar.
- Escribir funciones que dependen de estado global cambiante sin necesidad.
- Construir comandos concatenando texto no confiable.
- No controlar volumen, retornos ni caminos de limpieza.
- Repetir una operación que tiene efectos sin analizar idempotencia.

Un job idempotente busca que repetir la operación bajo condiciones definidas no cambie el resultado esperado más de una vez. Un resumen de registros es read-only y repetible; un envío de correos o una restauración real no lo es necesariamente. Distingue antes de configurar reintentos.

**Práctica:** modifica el modelo de 04-A en una copia local; agrega un caso negativo y confirma que los errores no se transforman en activos válidos. 

**Fuentes:** R33, R22, R37 y R38.
