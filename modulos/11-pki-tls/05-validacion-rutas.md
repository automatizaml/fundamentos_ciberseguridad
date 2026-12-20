# 05. Construcción y validación de la ruta de confianza

La firma de una hoja no basta. Un validador no recibe una afirmación de confianza de forma binaria por el solo hecho de que todos los objetos estén firmados. Debe encontrar una ruta hasta un ancla de confianza que ya conoce, y verificar las restricciones de cada eslabón para el uso solicitado. La construcción de ruta es una búsqueda; la validación de una ruta candidata es un procedimiento de decisión. RFC 5280, sección 6, distingue el algoritmo de validación de la política local de confianza (R151).

## Del certificado al grafo

Imaginemos un cliente que recibe hoja H (portal.test), intermedia I y un almacén local con R. El nombre issuer de H coincide con el subject de I, y el AKI de H puede ayudar a seleccionar el SKI de I. Ninguna coincidencia textual constituye por sí misma evidencia de posesión de clave: la firma de H debe verificarse con la clave pública de I. Idem I con R. Una CA puede tener certificados cruzados con otra CA: un mismo sujeto y clave pueden aparecer en distintas rutas, con restricciones y expiraciones distintas. No basta usar un diccionario indexado por CN. Se construyen alternativas finitas, evitando ciclos, limitando profundidad y tamaño de entradas.

```mermaid
flowchart TD
 H["H: SAN portal.test, CA=false"] --> I["I: CA=true, pathLen=0"]
 I --> R["R: ancla local, CA=true"]
 H -. "issuer no encontrado" .-> X["Ruta incompleta: rechazo"]
 I -. "otra raíz sin confianza local" .-> Y["Rechazo"]
```

El servidor transmite su hoja primero y las intermedias necesarias después. Normalmente no necesita transmitir la raíz: incluirla no la instala como ancla. Un cliente sin I podrá recuperar una intermedia dependiendo de su implementación y política AIA, pero otro cliente no; no dependas de recuperación automática. Una máquina que almacenó I previamente puede ocultar una configuración incompleta. Nuestro laboratorio no descarga intermedias.

## Evaluación por capas

Para cada ruta candidata se establece fecha de referencia, propósito, restricciones de nombre y políticas. Se validan las firmas sobre los bytes exactos de TBSCertificate; no se reserializan campos de forma arbitraria. Se rechazan certificados fuera de notBefore/notAfter, extensiones críticas no entendidas, CA no autorizada y usos de clave incoherentes. Las CA no finales deben satisfacer BasicConstraints CA=true y, si la extensión KeyUsage está presente, keyCertSign. Una hoja de servidor debe satisfacer el perfil requerido por el cliente: autenticación de servidor, uso compatible con la clave y nombre de referencia.

pathLenConstraint limita el número de certificados CA intermedios no autoemitidos que pueden seguir al certificado en una ruta válida; no cuenta la hoja. I con pathLen=0 puede firmar hojas, pero no delegar en una nueva CA intermedia ordinaria. R con pathLen=1 admite I y H. Un ancla de confianza no necesariamente se procesa como certificado normal de la ruta RFC: el cliente puede configurar una clave y restricciones fuera del objeto. Por esto un valor escrito en una raíz no sustituye política local de anclas. La biblioteca puede aplicar requisitos adicionales.

NameConstraints delimita nombres permitidos y excluidos en subárboles de nombres DNS, IP y otros tipos según perfil. Una CA interna restringida a service.test no debería permitir emitir api.otro.test. El conjunto de restricciones acumuladas no puede ampliarse arbitrariamente por una CA descendiente. Las políticas de certificado, mappings y contadores de explicitPolicy/inhibitAnyPolicy constituyen otra dimensión, distinta de un nombre. Un validador de servidor específico puede no implementar todos los perfiles corporativos; revisa su documentación y casos de prueba.

| Situación | Prueba que falla | Consecuencia |
|---|---|---|
| R no está en Store del cliente | Anclaje | No confiable |
| Falta I | Construcción | No existe ruta disponible |
| Certificado de otra CA con igual CN | Firma/selección | No basta comparar cadenas |
| Hoja válida ayer, expirada hoy | Tiempo | Rechazo a la fecha actual |
| I con CA=false | BasicConstraints | No puede emitir certificados de ruta |
| Certificado de cliente usado como servidor | EKU/identidad | No satisface el propósito |
| H para api.test solicitada como portal.test | Nombre | Rechazo aunque firma y ruta sean válidas |

## Política, reloj y evidencia

Un problema frecuente en máquinas virtuales recién restauradas es el reloj. Certificado «not yet valid» no implica manipulación: compara UTC del cliente, hora de emisión, ventana de validez y fuente de sincronización. No resuelvas desactivando validación. El reloj de una prueba debe estar fijado cuando se quiere reproducir un caso. Cuando evalúas un certificado de un incidente, distingue la hora del incidente de la hora actual: validar a t hoy no determina el estado a t histórico.

Una cadena válida tampoco prueba ausencia de revocación. La comprobación de estado requiere datos y políticas adicionales (lección 07). No asumas que un éxito de OpenSSL verify, sin opciones de revocación, prueba que la CA no revocó la hoja. El resultado es relativo al almacén, fecha, propósito, implementación y opciones.

## Práctica

[Laboratorio D](laboratorios/D-cadena.md): usa el verificador de cryptography, no un algoritmo casero. En codigo/cadena.py, Store recibe solo las anclas explícitas; PolicyBuilder fija tiempo y construye verificador para DNS o IP de referencia. La función devuelve longitud de ruta o cero para una ruta rechazada. El resultado no sustituye un informe de error detallado; en producción preserva el motivo con cuidado de no exponer registros sensibles.

[Laboratorio P](laboratorios/P-openssl.md) repite con OpenSSL: verifica propósito sslserver, hostname e IP y proporciona I por separado con -untrusted. Contrasta las dos bibliotecas; diferencias de política no son necesariamente un fallo criptográfico. En una organización registra huella del ancla, origen, hora y política, no solo «OK».

**Autoevaluación:** ¿podría un servidor enviar su propia raíz para convertirse en confiable? ¿Cómo probarías que no estás dependiendo del caché de intermedias de tu navegador? Explica por qué una CA con pathLen=0 es útil pero no sustituye la protección de su clave.

Siguiente: [identidad de servicio](06-identidad-nombres.md).
