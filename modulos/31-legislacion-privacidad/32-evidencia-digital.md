# 32 · Evidencia digital, integridad, custodia y límites probatorios

SHA-256 permite verificar que dos secuencias de bytes coinciden con muy alta confianza bajo supuestos criptográficos. No responde cuándo existió el contenido, quién lo creó, si es verdadero o si se obtuvo lícitamente. Una cadena de hashes sin raíz confiable puede rehacerse. Una marca de tiempo local no equivale a sello de tiempo de confianza.

Procedimiento: registrar caso, propósito, autorización, fuente, método, herramienta/versión, tiempo/zona, hash, responsable, custodia, controles y copias. Separar original protegido y copia de trabajo. Documentar cada transferencia; limitar exposición y retener según obligación y necesidad. Cuando hay evidencia de trabajadores, proteger reserva y procedimientos aplicables. No incluir secretos o documentos reales en repositorio.

Ejemplo: el incidente afecta un PDF firmado. Verificar hash sobre bytes exactos mostrados/firmados, no sobre representación extraída; conservar versiones, eventos y evidencia de origen. Si un PDF es regenerado y cambia el hash, no tratar ese hash como firma del original. Documentar interpretación, incertidumbre y cadena completa.

[L27](laboratorios/L27-custodia.md) genera y valida cadena de eventos sintéticos; detecta modificación y pérdida si se compara ancla independiente. Código no firma ni acredita. Revisar [módulo 12](../12-firmas-pqc/README.md), [módulo 27](../27-respuesta-forense-restauracion/README.md).
