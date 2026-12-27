# 34 · Diseño de expediente probatorio de una FES

Una firma puede ser jurídicamente útil aunque no sea una firma digital criptográfica de la persona. La calidad de evidencia depende del flujo concreto. Diseñar un paquete de verificación que un tercero pueda interpretar sin acceso administrativo al SaaS.

**Componentes:** identificador y versión del documento, bytes inmutables, hash, identidad declarada y mecanismo de verificación, invitación, momento de exhibición, acto afirmativo de firma, alcance de representación, resultado, método y versión, fecha/zona, prueba de entrega, integridad del expediente. Evitar OTP en claro o información excesiva; separar identidad necesaria de logs operacionales.

```mermaid
flowchart LR
  A[Documento v1] --> H[Hash]
  H --> F[Manifestación de voluntad vinculada]
  F --> E[Expediente de evidencia]
  E --> V[Verificación de consistencia]
```

Caso: usuario abre documento A, administrador sustituye archivo por B mientras sesión abierta. El servidor debe vincular el acto a versión y digest mostrados, invalidar si cambia, impedir uso repetido y conservar el documento final. No confiar en un campo de hash enviado por el navegador sin verificación del servidor. La visualización también debe corresponder fielmente al contenido.

[L28](laboratorios/L28-documento.md) comprueba manifestación vinculada a hash, actor, fecha y versión. Detectar modificación no acredita identidad ni certificación; añadir evidencias de fuente y revisar requisitos especiales. Fuente [R935](referencia/fuentes.md#r935).
