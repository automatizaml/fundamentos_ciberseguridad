# 21. FIM: baseline, hash y atribución

[Índice del módulo](README.md) · [Código relacionado](codigo/fim.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de fim: baseline, hash y atribución. **Prerrequisito:** M24-M25 y las secciones anteriores.

FIM compara baseline y detecta alta/baja/modificación. Hash de bytes identifica cambio, otros atributos owner/mode/mtime necesitan evaluación. Cambio por actualización y no autorizado pueden producir igual señal. No previene ni prueba quién; combinar auditoría, proceso, cambio aprobado y ventana.

No recorrer todo filesystem. Seleccionar configuración/archivos de política; excluir temporales/logs rotativos si no aporta. No activar report_changes en documentos: puede almacenar diferencias sensibles. Docker host no garantiza visibilidad de contenedores/volúmenes, inventariar ubicación y ownership.

Práctica compara diccionarios de nombres y bytes ficticios; new/missing/changed. No mtime/owner, symlinks o traversal. XML restringe /opt/lab26/fixtures sin report_changes. Staging crea archivo inocuo, modifica y elimina sólo ese descartable, observa alertas y tiempo, ausencia de contenido. No tocar archivo real para test.

Ante alerta inesperada, conservar hash/metadata, consultar ventana cambios y dueño; no restaurar automáticamente archivo de producción. Comparar versión conocida y preparar reversión autorizada.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a fim.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R807 — [Wazuh 4.14 FIM](https://documentation.wazuh.com/4.14/user-manual/capabilities/file-integrity/index.html). Integridad.
