# 08 · Consentimiento verificable y separación entre actos distintos

**Objetivo:** diseñar un registro de consentimiento granular, versionado y revocable, sin confundirlo con autenticación o firma.

El consentimiento es expresión de voluntad para un tratamiento determinado. La legislación vigente exige autorización escrita cuando aplica el supuesto del art. 4. El art. 12 reformado contempla consentimiento libre, informado, específico, previo e inequívoco y mecanismo de revocación equivalente. No concluir que toda forma electrónica cumple automáticamente: conservar evidencia y revisar legislación y circunstancias. La asimetría de poder laboral hace especialmente importante separar la autorización de modalidad electrónica de otras finalidades.

## Tres actos que deben distinguirse

1. Autorizar un modo de confeccionar, gestionar, firmar y recibir documentación laboral electrónica según doctrina DT.
2. Consentir un tratamiento de datos cuando sea su fuente habilitante y bajo las condiciones aplicables.
3. Manifestar intención de firmar un documento o conjunto concreto.

Una pantalla «Acepto todos los términos» al momento de firmar contrato no prueba autorización laboral previa requerida, ni consentimiento específico de marketing, ni que el usuario recibió información de cada finalidad. La autorización de modalidad electrónica no legitima automáticamente cualquier tratamiento. En el caso laboral, la DT ha reiterado en 2026 que la autorización requerida debe constar previamente en contrato o anexo y que no basta ubicarla dentro del flujo de firma de cada documento.

## Diseño de registro

| Campo | Finalidad |
|---|---|
| subject_ref y tenant | scope sin publicar identidad |
| purpose_id y versión | qué finalidad aceptó |
| notice_id/hash | contenido mostrado a revisión |
| timestamp y canal | momento y procedimiento |
| decision | grant/revoke |
| evidence_ref | acto afirmativo/autorización escrita según caso |
| supersedes | historial, no sobrescritura silenciosa |

La revocación debe impedir usos futuros de esa base; no altera retrospectivamente todo acto anterior. Evita suprimir evidencia necesaria para demostrar proceso o cumplir deberes independientes, pero restringe finalidad y retención. No almacenar datos excesivos bajo pretexto de auditoría.

El [L06](laboratorios/L06-consentimiento.md) crea un ledger sintético en memoria con grants y revokes por tenant/finalidad/versión; resultado desconocido no autoriza. Prueba que un consentimiento para versión previa no se transforma automáticamente en otro. No implementar interfaz de producción a partir de ese ejemplo. Referencias [R927](referencia/fuentes.md#r927), [R929](referencia/fuentes.md#r929), [R941](referencia/fuentes.md#r941).
