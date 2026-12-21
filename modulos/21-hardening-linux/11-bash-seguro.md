# 11. Bash para automatización defensiva: quoting, errores y temporales

[Índice](README.md) · [Anterior](10-atomicidad.md) · [Siguiente](12-capabilities.md)

### Evitar que automatización se vuelva riesgo

Un script de administración tiene autoridad de quien lo ejecuta. Si se automatiza con sudo/root, errores de expansión de shell pueden modificar rutas, crear archivos públicos o interpretar datos como comandos. Trata cualquier parámetro como dato; quoting, arrays, rutas conocidas, validación y separación entre argumentos/opciones. Evitar eval, source de archivos no confiables, glob indiscriminado y interpolar ruta de usuario en shell. Usar '--' cuando herramienta soporta para terminar opciones. Una operación referida a destino debe ser inequívoca. No usar rm recursivo con variables sin guardas; el script de aula limpia solamente mktemp -d creado por él y falla si mktemp falla (set -e), con trap, quoting y --.

set -euo pipefail puede mejorar manejo de errores pero tiene excepciones (condicionales, subshell, listas &&/||, ciertos contextos); no es transacción ni rollback. test/if explícito cuando un fallo se espera. bash -n verifica sintaxis, no ejecución ni side effects; ShellCheck si disponible orienta, pero no demuestra seguridad. Usa log mínimo, no set -x cuando tokens/secretos en variables; nunca imprimir environment completo. Define dry-run que no aplica cambios y evidencia separada. Evita leer scripts remotos y ejecutarlos directamente; revisión de fuente, versión y firma según proveedor.

### Práctica Bash

bash_aula.sh establece umask 077, mktemp -d, trap de limpieza. Crea entrada propia, chmod 600, copia, stat verifica modo y cmp igualdad; devuelve modo=600 y copia_igual=si. Se ejecuta bash -n y bash script sin privilegios. Es Linux GNU stat, no equivalente en macOS. Evita usar la plantilla como instalador de hardening. Para automatización real con Ansible (o herramienta similar) plan de cambio, inventario propio, check/diff redactados (pueden exponer contenido), handlers controlados, idempotencia y revisión de módulos; no aplicar playbook genérico ni instalar en usuarios.

**Pregunta:** ¿set -e implica que un script revertirá el cambio anterior si falla el siguiente? No, sólo sintaxis de salida contextual. Diseña rollback y etapas atómicas.

## Práctica y comprobación

Realiza el [laboratorio 10](laboratorios/10-bash_aula.md) con [código original](codigo/bash_aula.sh). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R449, R452, R455 en [referencias](../../docs/referencias.md).
