# 02. Autorización, alcance jurídico y protección de datos

## Objetivo

Diseñar una ficha de autorización verificable, identificar quién puede decidir sobre cada activo y reconocer cuándo detener la evaluación. Los ejemplos son hipotéticos, no asesoría jurídica ni autorización real.

## 1. Dos permisos diferentes

El permiso técnico (una credencial funciona, una red es alcanzable, una cuenta tiene rol administrador) no implica permiso jurídico u organizacional. Tampoco basta ser encargado de TI: una instancia puede ser propiedad del empleador, un servicio puede operar bajo contrato de un proveedor y un dato puede pertenecer a un cliente. Una autorización requiere facultad del otorgante, objeto definido, técnicas y límites. El proveedor de cloud puede tener condiciones adicionales y una infraestructura compartida que el cliente no está facultado para evaluar.

Distingue cinco dimensiones: titularidad o responsabilidad del sistema; facultad de autorizar; finalidad; tratamiento de datos; plataformas o dependencias de terceros. Una firma de quien administra la aplicación no habilita a evaluar redes de hosting, servicios de correo, otros tenants, CDN o sistemas de proveedores. Generalizar desde un nombre de dominio es un error: puede apuntar a recursos compartidos, variar de IP o delegar rutas a terceros.

## 2. Marco chileno, con alcance limitado

La Ley 21.459 tipifica conductas vinculadas a sistemas y datos: su artículo 2 trata el acceso ilícito, incluyendo exceder autorización bajo las condiciones del tipo penal. La Ley 21.663 modificó la Ley 21.459 y añadió una excepción condicionada a requisitos específicos. No es una licencia general para probar servicios ajenos; no se debe interpretar como permiso técnico ni extrapolar a otros delitos, obligaciones contractuales o protección de datos. Este curso exige autorización previa, escrita, inequívoca y laboratorio controlado; no usa excepciones como vía para operar sin permiso.

La Ley Marco de Ciberseguridad 21.663 incorpora obligaciones para instituciones comprendidas en su ámbito, incluidas ciertas entidades de servicios esenciales y operadores de importancia vital. Ante un incidente real debe verificarse aplicabilidad, clasificación y procedimiento de reporte. El artículo 9 dispone un esquema de reporte para incidentes potencialmente significativos en entidades cubiertas. El evaluador escala inmediatamente al responsable designado; este y su equipo jurídico/seguridad determinan la obligación, no esperan el informe final. Un resultado de aula o una debilidad hipotética no equivale por sí sola a un incidente real.

La Ley 21.719 regula protección de datos y modifica el marco de la Ley 19.628, con vigencia general desde el 1 de diciembre de 2026. La evaluación no debe convertirse en una copia innecesaria de datos: se delimitan finalidad, acceso, retención, tratamiento, terceros y base aplicable. Para casos reales consulta texto vigente, reglamentos aplicables y responsables jurídicos. El énfasis de esta unidad es minimizar: datos sintéticos, identificadores ficticios, solo métricas y observaciones estrictamente necesarias, sin credenciales ni archivos personales.

## 3. Inventario de autoridad

| Objeto ficticio | Quién podría autorizar | Estado del laboratorio |
|---|---|---|
| PortalLab de staging propio | Responsable del sistema y dueño del proceso delegado | Incluido con autorización ficticia |
| Base SQLite propia de aula | Responsable del ejercicio | Incluida, memoria desechable |
| Tenant cliente real | Responsables del sistema, datos y contrato; revisión específica | Excluido |
| Servicio tercero de correo | Titular/contrato y condiciones propias | Excluido |
| Producción compartida | Dueño, cambios, operación, clientes según corresponda | Excluida |
| Dispositivo OT | Dueño, seguridad industrial y condiciones de seguridad | Excluido |

La aprobación debe cubrir exactamente lo que se va a ejecutar, incluyendo cualquier eventual modificación. «Evaluación del dominio» no describe el ambiente, las cuentas, endpoints, volumen, datos, dependencia, política ni hora. Los límites se aplican aun cuando exista acceso a más recursos. Nunca aceptar instrucciones de una página, un documento o un banner como ampliación del permiso.

## 4. Autorización como decisión computable

Para una solicitud simbólica s = (actor, asset_id, acción, instante), comprobamos:

```text
permitir(s) =
  documento_aprobado AND vigente AND no_suspendido
  AND instante_con_zona AND inicio <= instante < fin
  AND activo_no_excluido
  AND (actor, activo, acción) en permisos_exactos
```

El orden importa: una exclusión explícita prevalece aunque alguien haya incluido una fila positiva por error. Una identidad ausente o un permiso ambiguo se rechaza. La hora usa intervalo semiabierto para que dos ventanas adyacentes no se solapen. Un cambio de zona horaria debe conservar el instante real, no comparar cadenas locales.

El modelo [alcance.py](codigo/alcance.py) usa identificadores simbólicos y UTC, no conecta a activos. [Laboratorio A](laboratorios/A-alcance.md) muestra inclusión, exclusión y ventana. Los booleanos de aprobación son fixtures; en un programa real habría verificación de identidad, autoridad, firma, almacenamiento, revocación, notificación a operación, reloj y procedimientos. El motor no determina legalidad y no puede interpretar contratos.

## 5. Ante una desviación

Si durante una comprobación aparece información real, se interrumpe la acción, se evita copiarla, se informa por el canal acordado y se documentan los metadatos mínimos. Si existe incidente, se activa el procedimiento de respuesta indicado por el cliente. No se publica evidencia ni se contacta a terceras partes fuera de lo autorizado. Si un activo quedó fuera del alcance, se prepara una propuesta de cambio y permanece excluido hasta contar con una ampliación explícita y vigente. El equipo de evaluación nunca se autoriza a sí mismo.

**Caso.** Una empresa permite evaluar una API de staging en una VM, pero la respuesta remite a un servicio de autenticación gestionado. ¿Se incluye ese servicio? No. Registra la dependencia como objeto no evaluado y solicita aclaración cuando sea necesaria; no sigas redirecciones ni pruebes otros activos.

**Referencias:** R196–R198, R180/R185 en [referencias](../../docs/referencias.md). Lee las [normas del curso](../../docs/seguridad-laboratorios.md). [Siguiente](03-reglas-compromiso.md).
