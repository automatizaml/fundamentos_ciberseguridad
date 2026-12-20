# Lección 2.5 — Almacenamiento, consistencia y persistencia

[Anterior](04-memoria-y-aislamiento.md) · [Inicio](README.md) · [Siguiente](06-privilegios-y-arranque.md)

## 1. ¿Qué significa guardar?

La memoria volátil mantiene estado mientras dispone de condiciones de funcionamiento. Un dispositivo persistente conserva información más allá de una interrupción normal de energía, sujeto a su tecnología, estado y controladores. En un SSD, la memoria flash y el controlador administran bloques y operaciones internas; en un disco magnético, el mecanismo es diferente. No inferimos una tecnología concreta solamente observando el contenido de un archivo.

Un programa normalmente trabaja con archivos, no con celdas físicas. El sistema de archivos asocia nombres, metadatos y regiones de datos. Los directorios ofrecen rutas y el sistema operativo verifica accesos. Leer o escribir un archivo puede involucrar cachés, colas, operaciones de controlador y transferencias al dispositivo.

```mermaid
flowchart LR
    P["Programa"] --> B["Búfer de biblioteca"]
    B --> O["Sistema operativo"]
    O --> FS["Sistema de archivos / caché"]
    FS --> DEV["Dispositivo / controlador"]
```

Una llamada que devuelve éxito al escribir no implica necesariamente que todos los bytes llegaron físicamente a un medio resistente a pérdida de alimentación. Por eso distinguimos éxito de la operación, visibilidad y durabilidad.

## 2. Consistencia y atomicidad

Imagina que la empresa ficticia mantiene un registro simple con dos campos: versión y monto. Si se escribe directamente sobre el archivo existente y el programa se interrumpe en mitad de una operación, puede quedar un registro parcial. Un lector que espera JSON completo fallará.

Una estrategia limitada a un archivo: construir el nuevo estado, validarlo, escribir en un archivo temporal ubicado en el mismo directorio, sincronizar el contenido según la API disponible y reemplazar la ruta de destino mediante una operación de renombrado/reemplazo admitida por el sistema. Cuando la operación es atómica para la ruta, los lectores no deberían observar un estado intermedio producido por ese cambio de nombre.

No debemos confundir:

- **Atomicidad:** un cambio se observa como una unidad, dentro de las garantías de la operación.
- **Durabilidad:** el cambio se mantiene después de una falla, sujeto a las garantías del sistema de archivos y del dispositivo.
- **Consistencia:** el estado cumple las reglas que hemos definido.
- **Concurrencia:** varias operaciones pueden competir por un mismo estado; una operación atómica no evita por sí sola perder actualizaciones.

Si dos usuarios leen la versión 1, calculan resultados distintos y guardan versión 2, una actualización puede reemplazar la de otro incluso si el reemplazo fue atómico. Las bases de datos emplean mecanismos de transacciones, restricciones, aislamiento y registro; cada uno tiene condiciones que estudiaremos más adelante.

## 3. Sincronizar no equivale a un respaldo

El búfer de una biblioteca puede vaciarse al sistema operativo con flush. Algunas APIs ofrecen sincronización del archivo (en Python, os.fsync). La durabilidad de un renombrado tras pérdida de energía puede requerir sincronizar metadatos/directorio en plataformas que lo permitan. No todos los sistemas de archivos, discos, controladores o proveedores remotos tienen las mismas garantías.

El laboratorio utiliza flush, fsync del archivo temporal y os.replace, sin afirmar durabilidad absoluta ni simular una caída eléctrica. Trabaja dentro de un directorio temporal. La estrategia no crea automáticamente versiones de respaldo, ni bloquea concurrencia, ni protege contra un administrador malicioso, ni valida autorizaciones.

## 4. Seguridad y protección en capas

- Permisos: quién puede leer/modificar un archivo y su ruta.
- Cifrado de almacenamiento: reduce algunos riesgos de acceso no autorizado al medio en reposo; no impide necesariamente que una aplicación autenticada lea el contenido.
- Validación: interpreta el archivo y limita tamaños, tipos y valores esperados.
- Integridad: permite evaluar cambios contra referencia según el método.
- Respaldo y recuperación: conservan estados recuperables y requieren ensayo.

Cuando decides un diseño de almacenamiento, pregunta: ¿qué falla se quiere tolerar?, ¿qué operaciones deben ser indivisibles?, ¿quién puede cambiar los archivos y directorios?, ¿cómo demostrar que la recuperación cumple RTO/RPO?

## 5. Práctica

En [02-D](laboratorios/02D-persistencia.md) crearás registros sintéticos. Un intento de actualización inválida será rechazado antes de escribir; el estado anterior permanecerá disponible y lo comprobarás con una prueba. Se observarán errores controlados de validación, no fallas físicas de dispositivo.

**Fuentes:** [R08 y R13](../../docs/referencias.md).
