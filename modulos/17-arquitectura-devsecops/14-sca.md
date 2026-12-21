# 17.14 — SCA, dependencia fijada y aviso aplicable

[Índice](README.md) · [Laboratorio N](laboratorios/N-sca.md)

**Objetivo:** entender cómo la identidad de componentes afecta al análisis de composición y por qué un resultado vacío no es garantía.

SCA (Software Composition Analysis) examina componentes de terceros, versiones, dependencias transitivas, avisos y, en herramientas más amplias, licencias y políticas. Un archivo de requisitos puede declarar un rango, un lock resuelve versiones, un build instala artefactos y un inventario describe lo que realmente se entrega. Pueden divergir. Un nombre de paquete sin ecosistema y versión no identifica una dependencia de manera inequívoca. El módulo 15 mostró la comparación nativa de versiones y backports. Aquí usamos identificadores privados ficticios lab-util y lab-parser, sin publicar ni instalar paquetes.

LOCK contiene versión exacta y un campo sha256. En este fixture los hashes se calculan sobre textos sintéticos que representan material de aula, no paquetes reales descargados. El validador comprueba forma de versión decimal exacta simple y digest hexadecimal, no implementa SemVer completa, PEP 440, Debian ni resolución de rangos. NO usar el modelo para clasificar avisos reales.

Los dos avisos LAB-001 y LAB-002 contienen conjuntos de versiones afectadas enumeradas. El ejemplo lab-util 1.2.0 no coincide con 1.1.0; lab-parser 2.0.0 no coincide con 1.9.0. Si los datos se declaran vigentes, el programa devuelve SIN_COINCIDENCIAS_EN_FIXTURE. Con versión ficticia afectada aparece el id del aviso. Con vigencia no establecida, SIN_DATOS_VIGENTES; no se convierte en vacío aprobado. Un lock de forma incorrecta se rechaza. La bandera actual representa una condición suministrada de aula, no consulta de fecha, proveedor avisos o verificación de firma. No se descargan feeds. El integrador declara actual=True solo para esa tabla sintética fija.

## Identidad, disponibilidad y licencia

Fijar una versión limita deriva, no prueba autenticidad ni integridad del contenido; verificar digest anclado a fuente confiable, repositorio, procedencia y revisión. Una versión fijada también puede quedar obsoleta: planificar actualizaciones y retest. Al evaluar dependencias indirectas, mantener resolución y plataforma, arquitectura, extras y entorno. Un paquete de desarrollo no fue necesariamente incluido en runtime; comprobar lo que realmente se ejecuta. SCA de avisos no prueba licencias válidas, incidentes no publicados, secretos ni lógica de negocio.

**Actividad:** cambia solamente la versión ficticia de lab-util a 1.1.0 y conserva registro de la discrepancia. Declara datos no vigentes y comprueba el estado; justifica por qué un gate real bloquearía por datos insuficientes. No instales paquetes de aula ni emplees nombres externos. Referencias R255, R246, R288; módulo 15.
