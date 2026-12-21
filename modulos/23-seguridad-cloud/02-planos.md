# Lección 02 — Plano de administración, control, datos y recuperación

[Índice](README.md) · [Anterior](01-modelos.md) · [Siguiente](03-vps.md)

Un recurso cloud tiene al menos dos maneras de afectarse: la aplicación lee/escribe datos (plano de datos), un operador llama API para cambiar configuración o estado (plano de control), y autoridades de administración/identidad delegan acceso al control. El proveedor además opera infraestructura física y servicios de soporte. La consola web, API y CLI son interfaces del plano de control; no confundir sesión SSH al invitado con autoridad de la cuenta cloud.

~~~text
identidad nominativa + MFA -> control provider -> VM/volumen/red
cliente HTTPS ---------------------------> proxy -> API -> DB
backup writer -> copia separada -> restaurador autorizado
auditor -> registro externo (sin capacidad de modificar release)
~~~

Un administrador de red puede cambiar reglas sin conocer datos DB; un operador de aplicación puede acceder sólo al endpoint y estado de su servicio; el rol de backup puede escribir copias sin poder borrar retención. Los operadores cloud a veces pueden adjuntar/copiar discos según permisos: cifrado-at-rest con clave del proveedor no equivale a ocultar datos frente a todos los principals administrativos. Diseña y prueba separación de deberes, con elevación temporal y logs.

Inventario: identificador del recurso (provider/account/region/id), función, entorno, owner, clasificación, dependencias, criticidad, endpoint previsto, clave/versión referida, backup y estado. Evita exponer identificadores reales en repositorio público. Un nombre humano de VM no siempre es único; usa identidad verificable. El script inventario.py detecta duplicado, owner vacío, dependencia ausente y cruce de entorno (fixture). En mundo real la CMDB y recursos del proveedor pueden divergir; reconciliar sin confundir metadatos con recursos accesibles. No enumera recursos ni consulta hosts externos.

## Práctica y evidencia

- [Laboratorio 02: inventario](laboratorios/02-inventario.md) · [Código](codigo/inventario.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R599, R601, R602 en el [catálogo de fuentes](../../docs/referencias.md).
