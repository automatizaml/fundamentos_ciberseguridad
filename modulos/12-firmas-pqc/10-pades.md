# 10. PAdES, revisiones incrementales, cofirmas y niveles B-B/B-T/B-LT/B-LTA

**Objetivo:** evaluar qué cubre cada firma dentro de documento PDF y distinguir formato de firma, longevidad de evidencia y decisión jurídica. ISO 32000-2, ETSI EN 319 142-1 V1.3.1 (2026-11, R177) y ETSI EN 319 102-1 (R178).

## 1. Revisiones incrementales

PDF soporta actualización incremental: en vez de reescribir bytes anteriores se anexan nuevos objetos o versiones de objetos, referencias, trailer con referencia a revisión anterior (/Prev según estructura) y EOF. La revisión inicial permanece como prefijo. Una firma en revisión R1 suele cubrir bytes desde comienzo hasta EOF de R1, excepto su propio Contents. Una firma R2 posterior cubre bytes de revisión nueva, incluida firma antigua, excepto nuevo Contents; el espacio adicional de otra revisión no invalida automáticamente el digest R1. El lector resuelve el estado final según estructuras y reglas. Por ello «firma válida» puede significar que revisión previa es íntegra, no que lo mostrado hoy fuera aprobado por firmante de R1.

```text
R1  [original + objetos + Sig1 + xref + EOF1]
R2  [todos bytes R1][objetos añadidos/revisados + Sig2 + xref + EOF2]
R3  [todos bytes R2][evidencia DSS + DocTimeStamp + EOF3]
```

El validador identifica cada revisión, ByteRange completo, modificación diferencial, naturaleza de cambio y permiso aplicable. Alertar si hay cambios no firmados o no permitidos, y presentar al usuario resultado de cada firma y revisión. Si se añadió otra firma en campo predefinido, y la política permite esa operación, la primera firma puede continuar válida con modificación permitida. Si se cambió el texto de contrato, no corresponde tratar nueva revisión como si primera firma cubriera modificación. 
DocMDP permite restricciones de cambios mediante firma de certificación; parámetros P representan, de forma general, no cambios (con reglas específicas de validación y excepciones de conservación según versión/perfil), rellenar formulario/firma y, en nivel más permisivo, ciertas anotaciones. FieldMDP restringe campos de formulario. No implantar reglas solo por número P; revisar ISO y perfil, clasificación de cambios y versión. El validador debe comprobar integridad de transform parameters, no aceptar afirmación arbitraria de permiso. Una firma de aprobación normal y firma de certificación tienen rol distinto. Evita que una herramienta de optimización «guardar como» reescriba un PDF firmado; para preservar, conservar original exacto.

## 2. Niveles baseline

ETSI especifica familias PAdES baseline. La versión de referencia consultada es V1.3.1, publicada noviembre 2026; confirmar perfil del lector/proveedor y actualizaciones. Los niveles no son años garantizados, ni equivalentes a legal FEA.

| Nivel | Propósito | Evidencia típica adicional |
|---|---|---|
| B-B | Firma básica según perfil | CMS/CAdES, atributos/certificado y estructura PDF exigidos |
| B-T | Tiempo confiable asociado a firma | Sello de tiempo sobre firma según requisitos |
| B-LT | Disponibilidad de materiales de validación | Certificados y estados (CRL/OCSP) necesarios incorporados, DSS según perfil |
| B-LTA | Preservación a largo plazo | Sellos de tiempo sobre documento y evidencia, ciclos de renovación |

Document Security Store (DSS) almacena certificados, OCSP y CRL usados en validación; VRI puede ayudar a relacionar información según formato y versión, no se debe asumir siempre obligatorio. Un DSS no hace la firma más fuerte matemáticamente ni autentica por sí solo evidencia incorporada: cada certificado/estado se debe verificar; el sello posterior cubre conjunto en revisión apropiada y da prueba temporal. Los elementos pueden incorporarse incrementalmente; algunas evidencias expirarán o algoritmos llegarán a ser débiles. Un documento B-LTA exige gestión a lo largo del tiempo, no solo generar un sello y olvidarse. DocTimeStamp usa /SubFilter /ETSI.RFC3161 y token RFC 3161; hash debe corresponder a los rangos del timestamp de documento. Distinto de signature-time-stamp atributo CMS que cubre bytes de firma del firmante.

## 3. Flujo de varias personas

Diseño de ejemplo: documento base se finaliza visualmente y se fija revision ID. Firmante A acepta hash de R0 y, mediante proveedor compatible, se crea R1 con firma A. Firmante B visualiza R1, verifica A según política y firma R2 con B. Afirmaciones de negocio deben especificar si cada actor aceptó contenido sustantivo de R0 o revisión firmada; establecer vínculo de revisiones, digest y metadata. Si se generan dos archivos independientes R1a y R1b a partir de R0 no se fusionan simplemente por concatenar bytes de ambas ramas: sus offsets, referencias y contenido cubierto difieren. El backend debe serializar actualización incremental o utilizar un diseño de firmas detached independientes sobre manifiesto común, sin afirmar que ambas son firma PDF integrada. Si se modifica documento sustantivo, crear nueva versión y recabar firmas de política requerida. No trasplantar firmas.

Una alternativa de firma electrónica simple: cada persona acepta revisión exacta y servicio conserva evidencias firmadas en paquete separado, luego produce certificado de finalización. Ese reporte no reemplaza el archivo original ni demuestra que todas personas generaron firma digital individual. Si el reporte se superpone a PDF ya firmado, producirlo como archivo separado o revisión permitida y verificar de nuevo cada firma, no pintar sobre bytes cubiertos. 
Política de orden: roles secuencial o paralelo dependiendo de negocio, mínimo de firmas, causal de cancelación, cambios de versión y control de representación. Al final exigir cada actor requerido, no «hay una firma válida». Para transacciones simultáneas, bloquear revision_id o usar control optimista con comprobación de versión; la política de mútua exclusión debe ser atómica y recuperable.

## 4. Lectores y evidencia

El «candado verde» de un visor es su resultado según almacén y política; no traslada automáticamente a jurisdicción ni a otro verificador. Entregar reporte con firmante, huella, algoritmo, estado de cobertura, timestamp, evidencia revocación, política, versión del validador y restricciones de modificación. Un documento PAdES puede ser de perfil sintáctico reconocido pero resultado indeterminado por cadena, evidencia o algoritmo. Un documento que valida criptográficamente puede no ajustarse a perfil PAdES. Distinguir tres resultados. 
En el laboratorio J se rechaza cualquier cambio posterior por diseño. Se ofrece variante CMS con ESS, no implementación completa de niveles, DSS, DocMDP, revisión múltiple o auditoría de conformidad. Un equipo real debe ensayar con verificador PAdES reconocido y corpus representativo propio, versiones de lector, pruebas de modificación permitida/prohibida, firmas cruzadas y restauración. Esta unidad no altera PDF productivos.

**Ejercicio de diseño:** dibuja R0/R1/R2/R3, escribe exactamente qué protege cada rango y qué decisión debe mostrar verificador. ¿Qué hacer si una firma A válida solo cubre R1 mientras un nuevo texto en R2 no fue aprobado por A? Relaciona con [J](laboratorios/J-pdf.md) y [N](laboratorios/N-validacion.md). 
Siguiente: [sellado de tiempo](11-sellado-tiempo.md).
