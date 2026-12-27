# 09 · Finalidad, minimización, calidad y transparencia

**Objetivo:** diseñar un tratamiento con finalidad explícita, campos necesarios y aviso verificable.

Toda colección de información debe responder a un propósito. Si un formulario de firma exige RUT, correo y un código, distingue cada necesidad: identificar, contactar, autenticar formalmente y registrar prueba. ¿Realmente se requiere dirección física, teléfono, fecha de nacimiento, copia de cédula o geolocalización? En muchos casos no. Cada dato adicional aumenta superficie de exposición, costos de conservación y obligaciones de atención. 

En el régimen actual, art. 9 regula uso acorde a fines y exactitud. En régimen futuro, art. 3 desarrolla principios de licitud/lealtad, finalidad, proporcionalidad, calidad, responsabilidad, seguridad, transparencia y confidencialidad. Art. 14 ter amplía deber de información, incluyendo política y versión, identificación del responsable y canales. Art. 14 quáter establece protección desde diseño y por defecto. Los artículos se consultarán a su vigencia.

## Inventario y aviso por operación

| Operación | Campos candidatos | Campos descartados | Razón |
|---|---|---|---|
| enviar invitación | id documento opaco, correo | remuneración en asunto, RUT en URL | evitar filtración en mail/log |
| firmar documento | id actor, versión, evidencia | OTP en claro, huella biométrica por defecto | preservar intención sin exceso |
| soporte | ticket, id opaco, estado | PDF entero de cliente en ticket | diagnóstico mínimo |
| analítica | conteos y tiempos agregados | texto documento, prompts | medir sin exposición |

El aviso de privacidad no es solo un footer. Debe permitir comprender responsable, finalidades, datos, destinatarios, conservación, canales y derechos según normativa correspondiente. Una política publicada no prueba que el usuario la vio o que se ejecutó correctamente. Conserva versión y evidencia cuando sea necesaria; no copiar aviso genérico de otro proveedor. Si el cliente define la finalidad, coordina quién entrega su aviso y cómo se evidencia. 

La calidad afecta integridad. Un trabajador cambia correo, empresa o nombre; el modelo debe verificar fuente y actualizar derivados; no editar silenciosamente un documento firmado preservando el mismo identificador de bytes. Registro maestro y evidencia jurídica tienen necesidades distintas: corrige maestro y documenta procedimiento de corrección contractual, conservando versiones permitidas.

**Práctica:** [L07](laboratorios/L07-minimizacion.md) valida campos de solicitud de aula permitidos por finalidad; política niega extras. Adapta [registro](plantillas/02-tratamientos.csv), [aviso](plantillas/04-transparencia.csv). Fuente [R927](referencia/fuentes.md#r927), [R929](referencia/fuentes.md#r929).
