# 44 · No conformidad, causa raíz, corrección, acción correctiva y mejora

**Competencia:** evitar que se cierre un hallazgo sin corregir el mecanismo que lo produce.

Una corrección resuelve el caso detectado; una acción correctiva actúa sobre causa para evitar repetición. Por ejemplo, revocar permiso incorrecto corrige una cuenta, pero si el procedimiento de salida no notifica a TI, volverá a ocurrir. No conformidad significa incumplimiento de criterio aplicable; una oportunidad de mejora puede existir sin incumplimiento. Un riesgo abierto no es siempre una no conformidad si se acepta de acuerdo con requisitos y criterios, y una no conformidad no se elimina por reclasificar riesgo.

## Método de análisis causal

Describir hecho, criterio, alcance y evidencia. Contener consecuencia. Analizar mecanismo de causa con técnicas como 5 porqués o Ishikawa, sin caer en culpar a personas. Si se concluye «error humano», pregunta qué interfaz, procedimiento, carga o revisión permitió/agravó error. Distinguir hechos y hipótesis; validar causa donde sea posible.

Caso hipotético: prueba de restore pierde objetos. «Porque operador olvidó exportarlos» puede ser causa próxima; «porque runbook solo cubre DB, inventario no contempla objetos y prueba mira arranque» son causas del sistema. Corrección: restaurar fixture completo y no autorizar retorno hasta validar. Acción: actualizar inventario, definir punto consistente, automatizar reconciliación, añadir prueba negativa y formar suplente. Eficacia: repetir con objeto faltante y prueba integral positiva, revisar versiones/cobertura. Si persiste laguna, reabrir.

## Seguimiento

Campos: hallazgo ID, criterio, hecho, riesgo, causa, corrección, acción, responsable, fecha objetivo, evidencias, retest, decisión de cierre, revisión. Una acción «capacitar» sin competencia observable es vaga. Una acción «aplicar MFA» necesita universo, excepciones, bypass y recuperación segura. El resultado observado puede cambiar estimación residual y SoA. Métrica de cierre debería contar verificación, no solo ticket cerrado.

No necesitas análisis extenso para todo defecto menor, pero sí profundidad proporcional al riesgo y recurrencia. Revisa efectos colaterales: automatizar eliminación de permisos sin gestionar cuentas críticas puede dañar continuidad. La mejora es ciclo que compara resultado esperado, observado y decisión.

**Práctica:** [acciones](laboratorios/L33-acciones.md). Rechaza estado cerrado si no hay retest favorable, dueño o causa cuando es requerida. Usa plantilla; produce escenario de acción vencida e identifica escalamiento.
