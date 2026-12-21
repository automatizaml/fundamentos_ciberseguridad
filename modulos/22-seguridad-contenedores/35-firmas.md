# 35. Firma de imágenes, Ed25519, confianza y Sigstore/Cosign

[Índice](README.md) · [Anterior](34-vex.md) · [Siguiente](36-slsa.md)

**Objetivo observable:** explicar el mecanismo y sus límites; identidad esperada/subject y firma Ed25519 sobre bytes del mensaje. No imprimir clave.

Un digest demuestra igualdad de bytes respecto a valor de referencia; una firma digital vincula mensaje a clave bajo supuestos criptográficos. Verificar signature es insuficiente si la clave/identidad no es la autorizada o el mensaje no corresponde al artefacto que se desplegará. En el laboratorio Ed25519 de biblioteca real, se genera clave efímera en memoria y se firma JSON de perfil cerrado con subject digest, builder y commit. Se verifica firma sobre bytes serializados y compara digest/builder esperados; mutar commit produce firma inválida. Firma de 64 bytes; no se imprime clave o firma. No es JWS, DSSE, Cosign ni verificación de certificado.

En Cosign/Sigstore la modalidad con clave y keyless difieren. Keyless vincula identidad OIDC a certificado de corta duración (Fulcio), usa mecanismos de transparencia (Rekor) y bundle/evidencia según edición. Verificador necesita raíces correctas, identidad e issuer esperados, subject y política, además de evaluar evidencia temporal/transparencia según modo y versión. No aceptar cualquier firma "válida" ni usar regex de identidad excesivamente amplia. Los certificados keyless son temporales; la validez histórica se evalúa con evidencia/tiempo según protocolo. La firma no prueba que un artifact no contenga vulnerabilidades o que el builder haya sido seguro; autoriza origen/identidad según política.

~~~text
D aprobado + firma(D, contexto)
   -> verificar con trust root/identidad esperada
   -> comparar D con release solicitado
   -> evaluar SBOM/procedencia/gate
~~~

Si GitHub workflow autorizado firma digest de staging y producción usa tag distinto, no hay vinculación efectiva. En promoción exige directamente digest de imagen verificada. Define quién puede firmar, qué repositorio/workflow/ref, cómo se revoca confianza y cómo se verifica offline cuando requerido. No generar firmas con identidad real ni subir a transparency log en aula. Consulta versiones actuales (Cosign 2/3 cambian bundle/sintaxis); anexo no promete operación real.

## Consolidación práctica

Realiza el [laboratorio 26](laboratorios/26-firma.md) con [código original](codigo/firma.py). Modificar commit, otra clave, builder o digest esperado rompe validación. No Cosign. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R581, R582, R583, en [referencias](../../docs/referencias.md).
