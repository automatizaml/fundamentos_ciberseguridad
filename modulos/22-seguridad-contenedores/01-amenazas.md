# 01. Modelo de amenazas de contenedores y ciclo de vida

[Índice](README.md) · [Siguiente](02-arquitectura.md)

**Objetivo observable:** explicar el mecanismo y sus límites; explica decisión de frontera según kernel y confianza, capacidad y dispositivos.

## Qué estamos protegiendo

Docker no es un firewall, ni un hipervisor, ni un lenguaje de autorización para el negocio. Su ventaja es empaquetar y ejecutar procesos con un entorno reproducible y fronteras de recursos; una mala configuración puede dar acceso a la infraestructura que nunca necesitaba la aplicación. El objetivo es proteger datos, integridad de software, identidades, disponibilidad y operaciones con controles independientes y evidencia que se pueda repetir. El administrador de un VPS necesita razonar tanto sobre la imagen que recibe como sobre el daemon que la ejecuta.

En NIST SP 800-190 se estudian riesgos ligados a imágenes, registros, orquestadores, contenedores y host. Podemos mapearlos a una cadena operativa:

~~~text
commit -> build -> imagen/digest -> registry -> verificación -> ejecución
  |         |          |              |             |             |
 autor    runner    componentes      IAM          política      host
                                                     |
                                       evidencia / salud / rollback
~~~

Ejemplo: Firmatraza recibe PDF, crea una versión firmada y registra evidencia. Una dependencia insegura en el parser representa un riesgo de proceso; un error de autorización de documento representa una falla de aplicación aunque el contenedor esté perfectamente aislado; una credencial de registro comprometida puede permitir sustituir un tag; un mal backup puede hacer irrecuperables documentos aunque todos los controles preventivos pasen. Diferenciar causa, activo, actor, frontera y consecuencia evita confundir un control con toda la seguridad.

| Frontera | Control previsto | Evidencia |
|---|---|---|
| código -> artefacto | revisión, build fijado | commit, digest, procedencia |
| registro -> runtime | verify y política | identidad y subject exacto |
| runtime -> host | UID, NNP, seccomp, MAC, mounts | efectivo en staging |
| servicio -> servicio | segmentación y auth | positivo y negativo |
| datos -> backup | consistencia y separación | restore medido |

La unidad se trabaja sobre fixtures sintéticos y no autoriza analizar ni desplegar sobre tus VPS. Los modelos permiten probar decisiones, pero una evaluación integral exige pruebas operativas y un gate cuya ausencia de evidencia es explícita.

## Consolidación práctica

Realiza el [laboratorio 01](laboratorios/01-virtualizacion.md) con [código original](codigo/virtualizacion.py). Caso sin capacidad para workload no confiable devuelve REVISAR_CAPACIDAD; no confiar automáticamente en contenedor. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R516, R517, R518, en [referencias](../../docs/referencias.md).
