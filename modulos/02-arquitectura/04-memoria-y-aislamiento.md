# Lección 2.4 — Memoria, jerarquía, espacios virtuales y permisos

[Anterior](03-cpu-ejecucion.md) · [Inicio](README.md) · [Siguiente](05-almacenamiento.md)

## 1. Memoria y latencia

Un computador utiliza distintos niveles de almacenamiento de información temporal. Los registros son parte del estado arquitectónico del núcleo, los niveles de caché mantienen copias o datos en estructuras optimizadas, y la memoria principal aporta mayor capacidad. El almacenamiento persistente normalmente es más lento que la DRAM en acceso aleatorio, aunque el comportamiento real depende de tecnología y patrón.

La caché explota, entre otros principios, localidad temporal (un valor usado recientemente puede volver a usarse) y espacial (posiciones cercanas pueden utilizarse pronto). En vez de solicitar a la memoria principal cada byte aislado, una caché suele administrar líneas de tamaño fijo. Una consulta puede encontrar la información o requerir una transferencia desde niveles posteriores. No existe una única latencia o tamaño de línea para todos los equipos.

## 2. Espacio de direcciones

Una dirección virtual es una referencia utilizada por un programa en su espacio de direcciones. Una dirección física identifica una ubicación en la arquitectura de memoria de la máquina. El procesador y sistema operativo colaboran para traducir direcciones y aplicar permisos. El módulo de gestión de memoria (MMU) es una parte de esa infraestructura. El sistema operativo administra las estructuras de mapeo según mecanismos de la ISA.

Un ejemplo con páginas de 4096 bytes: una dirección virtual consta conceptualmente de número de página y desplazamiento. 4096 es 2^12, así que el desplazamiento requiere 12 bits. Para VA=0x2345, el número de página es 2 y el desplazamiento 0x345. Si esa página se asigna al marco físico 9, la dirección física del ejemplo es 9 × 4096 + 0x345 = 0x9345.

```mermaid
flowchart LR
    VA["Dirección virtual: página 2, offset 0x345"] --> T["Tabla de páginas / MMU"]
    T -->|Mapeo y permisos válidos| PA["Marco físico 9 + mismo offset"]
    T -->|Inválido o no permitido| E["Excepción: gestión por SO"]
```

El tamaño de página es un supuesto ilustrativo, no universal. Sistemas modernos pueden utilizar distintos tamaños, múltiples niveles de tablas y traducciones adicionales en entornos virtualizados. El TLB (Translation Lookaside Buffer) guarda traducciones recientes para reducir el coste de buscarlas. Su funcionamiento y actualización de permisos dependen de arquitectura y sistema operativo.

## 3. ¿Por qué dos procesos pueden usar la misma dirección?

Dos procesos pueden tener espacios virtuales distintos. Una dirección virtual idéntica en ambos puede traducirse a marcos físicos diferentes. También pueden compartir deliberadamente ciertas páginas, por ejemplo una biblioteca de código o memoria compartida, con permisos controlados.

| Espacio | Página virtual | Marco físico | Permisos ilustrativos |
|---|---:|---:|---|
| Trabajador simulado | 2 | 9 | lectura y escritura |
| Servicio simulado | 2 | 12 | lectura y escritura |
| Biblioteca compartida | 4 | 15 | lectura y ejecución |

El aislamiento depende del mapeo, los permisos, el contexto actual de traducción y las comprobaciones de hardware; no del número de dirección visible. No debe equipararse una lista Python con memoria física real: el simulador del laboratorio representa una tabla de consulta en estructuras Python.

## 4. Pila, heap y regiones de un proceso

Un espacio de proceso contiene regiones con diferentes propósitos: código, datos, almacenamiento dinámico, pila y mapeos. Los detalles de ubicación, crecimiento y organización dependen del sistema operativo, ABI y runtime. La pila suele almacenar información asociada a llamadas; el heap se usa habitualmente para almacenamiento dinámico; no todos los lenguajes gestionan su memoria del mismo modo.

Un error de programación al escribir fuera de los límites de un objeto puede alterar otros datos en lenguajes que no ofrecen comprobaciones automáticas suficientes. La memoria con permisos de página protege regiones según su granularidad, pero no asegura por sí misma que cada variable dentro de una página se acceda correctamente. Los controles de seguridad se complementan: comprobación de límites, lenguajes seguros en memoria y políticas de páginas.

R/W/X representan lectura, escritura y ejecución. Una regla útil de diseño es evitar permisos innecesarios y, donde sea factible, no permitir que una zona sea simultáneamente escribible y ejecutable. Los sistemas reales pueden requerir transiciones controladas (por ejemplo, generación de código) y las garantías concretas dependen de configuración y plataforma.

## 5. Límites de observación

Una falta de página no equivale necesariamente a «violación de memoria»: podría resolverse cargando una página bajo demanda. Si el acceso es inválido o no permitido, el sistema operativo decide cómo notificarlo según su modelo. Una aplicación que recibe un error no necesariamente sabe cuál fue el detalle interno del mapeo.

El laboratorio C modela espacios con páginas de 16 bytes para facilitar cálculos. Comprueba límites, permisos y mapeos, pero no intenta leer direcciones de memoria nativas ni procesos ajenos. Es una simulación y no valida mitigaciones de un kernel real.

**Fuentes:** [R08, R09 y R10](../../docs/referencias.md).
