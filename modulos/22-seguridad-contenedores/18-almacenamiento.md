# 18. Capa escribible, bind mounts, volúmenes, tmpfs y datos

[Índice](README.md) · [Anterior](17-firewall.md) · [Siguiente](19-volumen-uid.md)

**Objetivo observable:** explicar el mecanismo y sus límites; cruza service, kind, source y mode con cuatro reglas de uso previstas.

Una imagen representa filesystem inmutable por diseño del artefacto, pero un contenedor tiene normalmente capa escribible. Al eliminar el contenedor se pierde esa capa, con excepciones asociadas a operaciones específicas de export/commit que no deben usarse como backup. Un volume gestionado persiste independientemente del ciclo de vida de un contenedor según operación y driver; un bind mount presenta un archivo/directorio concreto del host; tmpfs coloca datos temporales en memoria gestionada por kernel, donde swap/política pueden influir. La opción read_only del servicio afecta root filesystem; no vuelve automáticamente read-only los mounts adicionales.

| Tipo | Uso sensato | Riesgo |
|---|---|---|
| writable layer | scratch efímero si permitido | pérdida al recrear, crecimiento |
| volume | persistencia de DB o estado | acceso compartido, eliminación/backup |
| bind | config/artefactos autorizados | modificar host, rutas, propagación |
| tmpfs | archivos temporales pequeños | memoria, límite, no persistencia |

Un bind de la raíz del host o directorios de administración entrega una frontera muy amplia: no se necesita para alojar PDFs. Montar configuración de runtime read-only no impide que quien controla el host o daemon la cambie; revisa procedencia y owner. Los permisos de Linux y mapeos userns siguen aplicando; no pongas todos los volúmenes chmod 777 ante errores. Un mount puede ocultar archivos ya presentes en la imagen, lo que explica configuraciones inesperadas. No montes directorio padre con secretos sólo para acceder a un archivo.

El modelo permite api leer docs y worker escribir según política, DB escribir pgdata y API usar tmpfs. No implica que API pueda leer todos los documentos sin autorización por tenant. Los volúmenes no contienen una transacción común por sí mismos. Para Odoo, coordina PostgreSQL con filestore; para Firmatraza, datos/archivos/evidencia; para Deepquery, ACL/doc/índice. El anexo de restore muestra un contrato cerrado y una prueba de hashes sobre fixtures.

## Consolidación práctica

Realiza el [laboratorio 14](laboratorios/14-volumen.md) con [código original](codigo/volumen.py). API con docs rw o bind de host se rechaza; worker sí escribe docs; no monta. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R527, R551, R552, en [referencias](../../docs/referencias.md).
