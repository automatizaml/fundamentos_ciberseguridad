# 15.02 — Anatomía de errores de memoria, tipos y límites

[Volver al módulo](README.md) · [Laboratorio A](laboratorios/A-limites.md)

**Objetivos.** Explicar la relación entre bytes, longitud, representación de enteros, regiones de memoria y contratos; escribir validaciones antes de copiar o interpretar.

## Del dato al objeto

El procesador ejecuta instrucciones sobre direcciones virtuales y registros. La MMU y las tablas de páginas traducen direcciones y aplican permisos por página. En lenguajes con gestión explícita de memoria como C, una página legible no implica que cada posición pertenezca al objeto que el programa pretende leer. El compilador y el lenguaje definen tamaños, alineación, tipos, lifetime y límites de objetos. El sistema operativo puede impedir acceso a una página no mapeada, pero no sabe que este array de 32 bytes termina en su posición 31. Una validación de frontera pertenece al programa o al runtime del lenguaje, no solo al kernel. Un comportamiento incorrecto puede ser silencioso, producir excepción, devolver datos erróneos o detener el proceso. No se supone una consecuencia específica sin evidencia.

Imagina un mensaje de aula formado por dos bytes big-endian que especifican longitud y una carga de hasta 32 bytes. Si el tamaño de la entrada es T, la cabecera H y la longitud declarada L, el contrato correcto requiere T >= H, 0 <= L <= 32 y L <= T-H. Si el formato exige exactamente un mensaje, L = T-H. Comprobar primero T>=H evita restar con resultado inválido. En enteros acotados, comprobar longitud contra la resta restante evita depender de una suma susceptible de desbordamiento.

```text
entrada: [longitud alta][longitud baja][contenido]
índice:   0             1            2 .. T-1
zona autorizada de contenido: [2, T)
restricción: L <= T - 2
```

Por ejemplo, T=5, H=2, L=3 satisface el contrato. T=4, H=2, L=3 no. T=2 y L=0 satisface un mensaje vacío, si el protocolo lo permite. La validación verifica números, no ejecuta un caso de corrupción. En Python el slicing limita el resultado, pero un slice demasiado corto podría aceptarse silenciosamente si el contrato no compara longitud exacta. La seguridad de memoria del lenguaje no elimina errores semánticos.

## Diferenciar debilidades

- Lectura fuera de límites (CWE-125): lectura fuera de un objeto válido; repercusión potencial sobre confidencialidad y estabilidad.
- Escritura fuera de límites (CWE-787): modificación fuera de la extensión reservada. No se demuestra capacidad de control del proceso por conocer la clase.
- Uso posterior a liberación (CWE-416): una referencia permanece disponible más allá del lifetime válido del objeto. El uso incorrecto puede producir estado obsoleto o fallos difíciles de reproducir.
- Desbordamiento de entero (CWE-190): una operación excede la representación. En C, comportamiento difiere entre enteros con y sin signo; conversiones y promociones cuentan.
- Carrera (CWE-362): orden de operaciones concurrentes no garantiza un invariante. Adquirir una referencia y usarla después de liberar el recurso puede romper propiedad incluso si ambos métodos son válidos en pruebas aisladas.

Estas categorías pueden formar una cadena causal. Una longitud mal validada por conversión numérica puede terminar como un acceso fuera de límites, pero no se deben asignar todos los CWE por mera asociación. Identificar primero la causa sustentada en el código o aviso.

## Mitigaciones y evidencia

ASLR reduce previsibilidad de direcciones virtuales; NX/DEP impide ejecución desde páginas sin permiso de ejecución; canaries y comprobaciones de compilación pueden detectar ciertos errores; sanitizadores en builds de prueba comprueban diversas clases de error. Ninguno demuestra ausencia de defectos ni sustituye una comprobación de longitud. No se deshabilitan mitigaciones, no se muestra layout real, no se intenta provocar corrupción. Reescribir lógica con tipos seguros ayuda, pero la semántica del formato sigue siendo obligación del programa.

El [programa](codigo/limites.py) incorpora una función de frontera sin sumar desplazamiento+longitud y después decodifica únicamente el mensaje de aula. En el laboratorio se comprueban cabecera insuficiente, vacío válido, tamaño máximo, valor no entero y truncamiento. Las entradas son pequeñas cadenas constantes, sin IO ni destinos. El oráculo es aceptar solo un mensaje completo dentro del contrato.

Ejercicio: escribe el invariante antes de programar. ¿Qué cambia si se admiten múltiples mensajes concatenados? Se necesita declarar cuántos bytes consumió el parser; una condición menos estricta sin nueva especificación produce ambigüedad. Justifica el límite de 32 en aula, que no es límite universal en producción. Referencias R229–R231.
