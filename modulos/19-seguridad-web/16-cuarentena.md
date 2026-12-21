# 19.16 — Cuarentena, antivirus, CDR y promoción por identidad de bytes

[Índice](README.md) · [Laboratorio 16](laboratorios/L16-cuarentena.md) · [Código](codigo/cuarentena.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

Después de aceptar bytes bajo contrato de carga, no se deberían publicar inmediatamente. Cuarentena es un estado y frontera de acceso: el objeto no está disponible para usuarios o workers de negocio salvo componentes de revisión autorizados. La revisión puede incluir validación estructural, antivirus con versión/base de firmas, sandbox de procesamiento, Content Disarm and Reconstruction (CDR) y análisis humano según riesgo. Ninguna herramienta certifica ausencia de amenazas; requieren configuración, mantenimiento, aislamiento y política de decisión. No cargar ejemplos maliciosos en un curso de prevención. Probar con archivos sintéticos conformes/no conformes y estados de revisión simulados.

Un error común es asociar resultado de análisis al nombre de archivo y permitir que bytes se reemplacen antes de promoción. La evidencia debe vincular a identidad exacta (digest y tamaño/versión de objeto, política, motor, timestamp, alcance, decisión). Evitar TOCTOU: almacenamiento inmutable por versión/digest o operación atómica de referencia y validación; si cambia objeto, la revisión anterior no aplica. Diferenciar "sin coincidencias del motor", "limpio según política", "error", "no ejecutado", "bloqueado" y "rechazado". El control de autorización se vuelve a evaluar al promover. Un escáner desactualizado, con error o no disponible no se transforma en limpio. Si negocio decide excepción, exige dueño, plazo y controles compensatorios explícitos, no aprobación automática.

En Firmatraza habrá archivos que deban mantenerse exactos para firma o evidencia. CDR transforma el documento, por lo que el resultado es otro objeto con digest diferente. Diseñar original en almacenamiento restringido y artefacto de preview derivado con vínculo, política de conservación y validación independientes; nunca reemplazar un documento ya firmado sin evidencia. Separar acceso de scanner/worker al archivo del permiso de firma/descarga. Para documentos RAG, extraer texto dentro de compartimento sin autoridad de negocio, con acceso al objeto autorizado y sin egreso libre; resultados siguen siendo datos.

cuarentena.py es una máquina de decisión local: verifica que revisión de fixture esté ligada a SHA-256 de blob, coincide nombre de scanner ficticio y estado LIMPIO_MODELO, y que autorización sea True. Devuelve APTO_MODELO, no "limpio real"; sin evidencia PENDIENTE, cambio ARTEFACTO_DISTINTO, revisión insuficiente CUARENTENA y autorización no válida DENEGADO. No ejecuta AV/CDR ni parser; el scanner fixture no existe. Se utiliza digest real por identidad, no firma de evidencia autenticada. Para un pipeline operativo, registrar identidad de motor/política, proteger resultados contra modificación y comprobar revisión de objeto exacto en transacción/referencia. Si el sistema no puede confirmar el vínculo, detener promoción.

**Práctica:** comparar el digest de los mismos bytes y otros bytes de aula; comprobar que una revisión no se reutiliza. Diseñar tabla de estados CARGA → CUARENTENA → REVISADO → PUBLICADO, y transición de ERROR/PENDIENTE, con autoridad en cada paso.

## Referencias

R349, R355, R356; consultar [fuentes primarias](../../docs/referencias.md).
