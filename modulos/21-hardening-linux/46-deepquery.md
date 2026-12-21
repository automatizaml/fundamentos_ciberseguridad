# 46. Caso Deepquery: RAG, procesos, secretos y aislamiento

[Índice](README.md) · [Anterior](45-firmatraza.md) · [Siguiente](47-odoo.md)

La aplicación RAG tiene una API web, indexador, almacenamiento documental, vector store, modelo remoto o local y en ocasiones herramientas/agentes. Cada componente representa una frontera de confianza. El indexador lee documentos no confiables y puede consumir mucha CPU/RAM; no debe correr como root ni heredar credenciales globales de administración. El conector a LLM requiere egreso delimitado por destino y propósito, con protección de datos y presupuestos. El proceso encargado de responder debe autorizar cada documento por tenant (módulo 20); el host no puede resolver por sí solo ese requisito.

```text
API -> autorización -> retriever (colección/ACL)
  |                       |
  + -> modelo limitado    + -> vector store no público
Upload -> cuarentena -> indexador restringido -> índice
Admin/backup -> identidad separada, red administrativa
```

No almacenes claves API en repositorio, historial de shell o archivos web públicos. Las credenciales deben distribuirse desde mecanismo autorizado, con alcance, rotación y revocación. systemd puede exponer credenciales a unidades mediante mecanismos como LoadCredential/LoadCredentialEncrypted cuando edición y modelo de amenazas lo permitan; no garantizan protección frente a un root comprometido. Variables de entorno pueden ser necesarias para integración, pero no son un almacén de secretos intrínsecamente seguro; evita imprimirlas, protege el proceso y su configuración. Separar usuario de despliegue de runtime evita que una falla de escritura en un servicio modifique el código instalado.

Ejemplo de presupuesto simbólico: 4 GiB de VPS, ~1 GiB reserva 2 servicios críticos/OS, ~1,5 GiB indexador y ~1,5 GiB API/DB atendiendo a sus picos. Antes de aplicar MemoryMax mide working set y OOM en piloto, reserva headroom y reconfigura si la carga no encaja. Un límite exacto por sí solo no resuelve capacidad. Evita permisos amplios adicionales como CAP_SYS_ADMIN; el código de aula verifica una comparación de conjuntos, no privilegios reales.

## Práctica y comprobación

Realiza el [laboratorio 11](laboratorios/11-capacidades.md) con [código original](codigo/capacidades.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R441, R459, R511, R512 en [referencias](../../docs/referencias.md).
