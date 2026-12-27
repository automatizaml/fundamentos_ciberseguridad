# Guía de implementación aplicada · SaaS de firma y gestor documental

## 1. Diferenciar tres evidencias
La voluntad de usar documentación electrónica laboral, la aceptación de un tratamiento de datos personales cuando corresponda y la manifestación de firmar el documento concreto son actos distintos. Representarlos con registros y versiones distintas. El primero exige anticipación contractual según criterio DT; el segundo depende de fuente de licitud; el tercero se vincula a bytes y alcance de la firma. No insertar una única casilla que pretenda satisfacer los tres.

## 2. Modelo lógico mínimo

| Entidad | Claves/atributos conceptuales | Invariante |
|---|---|---|
| DocumentVersion | tenant, documento, version, digest, objeto | bytes de versión no se alteran |
| SignRequest | tenant, versión, actor, estado, plazo | no permite actor u objeto ajeno |
| WorkerAuthorization | tenant, persona, fecha, origen, estado | previa si aplica; papel disponible |
| ChannelVerification | solicitud, método, momento, resultado | prueba de canal, no identidad absoluta |
| SigningIntent | solicitud, digest, actor, fecha, decisión | solo tras vista y verificación |
| EvidenceEvent | correlación, método, resultado, versión | no contiene OTP ni secreto |
| Delivery | destinatario verificado, doc final, estado | entrega, rebote y reintento controlados |
| BatchManifest | conjunto congelado, representante, version | cada autorización validada |

El backend debe derivar tenant de sesión/autorización, no confiar en parametro de URL, consultar por clave compuesta y comprobar la versión actual. Para un lote, la revisión del representante precede al acto de firma. Un estado `SIGNED` no debe asignarse por la visita del enlace; el acto requiere solicitud explícita protegida y transición atómica. Un reintento después de respuesta perdida debe recuperar resultado anterior bajo identidad autorizada sin duplicar actos.

## 3. Flujo móvil y reanudación
- Inicio: invitación por correo personal cuando sea aplicable, referencia de alcance limitado.
- Pantalla: identidad y autorización según flujo; vista previa del documento y versión.
- Verificación de canal: desafío de duración adecuada, límites y reverificación si se pierde el contexto; guardar estado servidor.
- Retorno: reanudar con autenticación adecuada sin vincular por RUT conocido públicamente. No desacoplar referencia y actor; no registrar token en logs.
- Paso final: mostrar intención, digest vinculado internamente y documento; POST protegido; validar servidor y consumir una sola vez.
- Entrega: emitir copia final y evidencia de entrega al destino previsto; gestionar fallos de correo, sin copiar datos a soporte indiscriminadamente.

Una verificación de email no acredita por sí sola identidad civil ni segundo factor independiente. Dispositivo/huella no sustituyen validación; además introducen privacidad. Para magia por enlace, revisar previsualizadores de correo, expiración y comportamiento navegador, e impedir firma por GET. Evaluar requisitos DT y jurídicos antes de cambios. Ver capítulos 33–39.

## 4. Modelo de amenazas y prueba
Actor A con enlace válido no accede a tenant B; actor no autorizado no accede aunque conozca ID; versión cambia durante revisión, bloquear; enlace visitado por previsualizador, no firmar; reintento de confirmación no duplica; gestor sin poder no firma lote; entrega fallida genera pendiente; restore no publica documento revocado/suprimido cuando corresponda. Mantener evidencia positiva también: usuario válido puede completar y recibir el documento.

## 5. Dossier DT y comercial
Preparar capturas, manuales y pruebas de cinco exigencias de fiscalización y dos del trabajador; verificar ruta papel, consentimiento previo en contrato/anexo y remisión posterior a correo personal. No anunciar «certificado DT» por existencia de dictamen ni FEA basada únicamente en tecnología. Formalidades especiales, centralización y documentos concretos requieren revisión. Usar plantillas 14–16; gate de aula no habilita operación.

Fuentes: [Ley 19.799](../referencia/fuentes.md#r935), [Código del Trabajo](../referencia/fuentes.md#r937), [DT](../referencia/fuentes.md#r939), [ORD 521](../referencia/fuentes.md#r941).
