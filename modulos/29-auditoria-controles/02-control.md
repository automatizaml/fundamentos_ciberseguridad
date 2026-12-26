# 02. Riesgo, objetivo, control y evidencia

[Índice](README.md)

**Objetivo: traducir un riesgo a comprobaciones verificables.**

## Desarrollo

Riesgo: posibilidad de que una amenaza afecte un objetivo empresarial, con impacto e incertidumbre. Control: medida diseñada para reducirlo; puede prevenir, detectar, responder o recuperar. Objetivo de control: resultado esperado, no una lista de herramientas. Evidencia: registro contrastable de diseño, implementación o funcionamiento. El riesgo residual no desaparece por instalar software. M30 ampliará tratamiento.

Caso: Firmatraza permite descarga de PDF. Riesgo: cliente B lee documento A. Objetivo: que sólo sujetos con permiso del tenant correcto accedan. Controles: identidad vinculada por servidor, política en API, RLS o ACL de objetos, token acotado, logging minimizado. Criterio local C-01: usuario A obtiene documento A; B no; rol invitado no; sesión revocada no. Una sola prueba de A con resultado OK no es suficiente. Registrar versión de aplicación, tenant, tipo de rol, resultado esperado y observado. 

Diferenciar control preventivo (deny acceso), detectivo (alerta anomalía), correctivo (revocación) y compensatorio (limitación temporal de acceso más revisión). Un compensatorio exige evaluación aprobada y vigencia; no convertir falla a PASS por declararlo. 

## Práctica y referencias

Ejercicio: seleccionar un riesgo en nómina o RAG, formular objetivo observable y al menos un caso negativo. Referencia NIST SP 800-53 Rev5 (catálogo).

[Fuentes oficiales](referencia/fuentes.md).
