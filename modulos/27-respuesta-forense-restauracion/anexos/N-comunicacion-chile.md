# N. Comunicación y obligaciones de reporte en Chile

Este anexo enseña preparación, no asesoría jurídica ni determinación de aplicabilidad. La [Ley 21.663](https://www.bcn.cl/leychile/Navegar?idNorma=1202434&idParte=10496172) (art. 9), el [Decreto 295 de 2025](https://www.bcn.cl/leychile/Navegar?idNorma=1211466&idParte=10539243&idVersion=) y las [orientaciones ANCI](https://anci.gob.cl/preguntas-frecuentes-portal-anci/) son fuentes primarias. Consultadas el 26-12-2026; comprobar texto vigente y alcance con responsable jurídico. No enviar notificación real durante curso.

## 1. Decisión en paralelo a respuesta técnica
Identificar institución obligada según art. 4 y calidad OIV, servicio afectado, criterios de efectos significativos según art. 27, conocimiento del incidente y obligaciones sectoriales/contractuales. No asumir que una pyme SaaS queda automáticamente exenta ni obligada por su tamaño. Proveedor contratado puede tener obligaciones de aviso a cliente que no equivalen a reporte directo a ANCI. Crear expediente separado de comunicaciones con responsable, hora UTC/local, fuente y nivel de certeza; solicitar asesoría si duda, sin retrasar escalamiento interno. 

## 2. Esquema temporal de referencia
La [presentación oficial ANCI para servicios esenciales y OIV](https://anci.gob.cl/documents/4692/PPT_Presentacion_SE_y_OIV_VF.pdf) describe alerta temprana (máximo 3 h desde conocimiento), actualización general (máximo 72 h; plazo de 24 h para OIV cuando afecta el servicio esencial) e informe final en esquema de 15 días corridos. Determinar con texto jurídico vigente el punto de cómputo, requisitos particulares, actualización si incidente sigue en curso y obligaciones adicionales. No traducir plazos de ejemplo de codigo/plazos.py a obligaciones legales. No esperar a tener certeza absoluta cuando la norma exige alerta inicial; claramente identificar evaluación preliminar y datos no confirmados.
 
| Artefacto | Contenido mínimo de trabajo interno |
|---|---|
| Alerta temprana | Hecho observado, hora de conocimiento, institución/contacto autorizado, activos/servicio, impacto conocido y desconocido, medidas seguras en curso |
| Actualización | Cronología revisada, alcance e indicadores autorizados, impacto, hipótesis contrastadas, medidas y riesgos pendientes |
| Informe final | Evolución, impacto demostrado, causa si establecida, restauración y verificación, acciones correctivas, evidencia referenciada y brechas |
| Registro | Destinatario/canal, aprobador, momento de envío, acuse, versión, clasificación y retención |

No incluir tokens, contraseñas, documentos íntegros de clientes, evidencia personal innecesaria ni rutas sensibles en comunicaciones abiertas. Separar expediente original, copia de trabajo y versión divulgable. El propietario del reporte y asesor legal validan canal y alcance. No usar este curso para reportar incidentes reales; consultar [orientación oficial](https://anci.gob.cl/noticias/que-hacer-frente-a-un-incidente-de-ciberseguridad/) y [portal ANCI](https://anci.gob.cl/noticias/la-importancia-de-reportar/).

## 3. Ejercicio ficticio
Un acceso es denegado y existe una ventana de telemetría no cubierta. Se conoce a las 12:10Z (09:10 en UTC−03 en ejemplo). Distinguir hecho, ausencia y posible impacto. Elaborar cronograma con objetivos internos de 15 min para asignar responsable, 60 min para alcance preliminar y borrador; no son plazos legales. Registrar si existe alcance regulatorio como UNKNOWN, asignar revisión jurídica inmediata, preparar borrador sin afirmar extracción ni pérdida. Recalcular cuando nueva evidencia cambie hora de conocimiento; no modificar retrospectivamente timestamps previos. Comparar borradores por versión. Reporte real y sus requisitos no probados.
