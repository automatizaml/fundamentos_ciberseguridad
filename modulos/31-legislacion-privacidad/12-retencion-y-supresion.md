# 12 · Retención, supresión, anonimización y copias de seguridad

**Objetivo:** definir ciclo de vida verificable, distinguir eliminación lógica de física y preservar obligaciones aplicables.

Retención no es «guardar todo por cinco años»; cada categoría necesita finalidad, evento de inicio, fuente jurídica/contractual, período, excepción, dueño y medio de disposición. En la ley actual art. 12 contempla eliminación/bloqueo en determinadas circunstancias; principios de régimen futuro enfatizan limitar conservación y suprimir/anonimizar cuando cesa finalidad salvo excepciones. Nunca inventar plazos universales para nómina, contratos, facturas o evidencia. Consultar normas específicas, prescripción, litigios, obligaciones tributarias/laborales, y obligaciones del cliente.

| Artefacto | Evento de inicio | Pregunta |
|---|---|---|
| invitación no usada | expiración de enlace | ¿requiere conservar intento? |
| documento firmado | acto/terminación del contrato | ¿qué deberes de prueba/conservación existen? |
| log seguridad | evento | ¿cuánto es necesario para detección y defensa? |
| backup | fecha snapshot | ¿política de expiración y restore? |
| índice vectorial | versión fuente/revocación | ¿cómo eliminar derivados? |

Una solicitud de supresión no autoriza destruir evidencia bajo obligación de preservación o disputa. Legal hold mantiene solo scope necesario, con razón, autoridad y fecha de revisión, sin usar dato para otras finalidades. Tampoco justifica retener indefinidamente con «por si acaso». En DB activa, bloquear acceso ordinario puede ser una medida transitoria; borrado lógico no es eliminación definitiva. Datos en snapshots necesitan política de vencimiento, restricción, registro y reconciliación posterior. No prometer borrado físico garantizado de dispositivos/cloud sin evidencia.

## Restore y reaparición

Una copia antigua contiene dato eliminado después de snapshot. Si se restaura y habilita sin reconciliar, el dato reaparece. Solución conceptual: un ledger autorizado de supresiones/revocaciones con identificadores mínimos, aplicar después de restore antes de abrir servicio, restablecer ACL y comprobar derivados. Ese ledger también debe tener finalidad/retención y seguridad. Consistencia no se limita a filas: objetos, índices, cachés, exportaciones y terceros deben abordarse. 

El [L11](laboratorios/L11-retencion.md) clasifica decisión de política ficticia: conservar, HOLD, eliminar candidato. El [L12](laboratorios/L12-restore-privacidad.md) demuestra con SQLite memoria que snapshot revive una fila de fixture y la reconciliación la retira antes de exposición. No borra datos reales ni acredita disposición en almacenamiento externo. [R927](referencia/fuentes.md#r927), [R929](referencia/fuentes.md#r929).
