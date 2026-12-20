# 06. Identidad de servicio: SAN, nombres DNS, IP y comodines

Una ruta válida responde «una CA que confío emitió esta clave y estas afirmaciones». Todavía queda por demostrar que coincide con la identidad que el cliente quería contactar. RFC 9525 (R152) define verificación de identidad de servicio TLS. Conviene separar referencia (construida por la aplicación a partir de configuración/URI confiable) e identidad presentada (certificado). No construyas la referencia a partir del certificado presentado: eso haría circular la comprobación.

## Del URI al nombre de referencia

Para https://portal.test:9443/contratos/77, el nombre DNS de referencia es portal.test. Puerto y ruta no forman parte del DNS-ID. El nombre no debe cambiar simplemente porque una consulta DNS devuelva un CNAME o una dirección IP distinta. Si el servidor devuelve una redirección a otro origen, la siguiente conexión adquiere otro nombre de referencia. Si la aplicación accede por una IP literal como https://127.0.0.1:9443, tiene que comprobar un IP-ID, no comparar el texto de esa IP con una entrada dNSName.

Subject Alternative Name (SAN) es una secuencia de GeneralName codificados con tipos distintos. dNSName usa IA5String; iPAddress almacena bytes de 4 o 16 octetos para IPv4 o IPv6. UniformResourceIdentifier tiene semántica distinta. Los clientes modernos no deben recurrir al CN obsoleto para identificación de servicio según RFC 9525; la comprobación exacta sigue dependiendo del perfil de aplicación y de versiones heredadas, que no deben confundirse con recomendaciones.

| Referencia | Identidad presentada | Resultado esperado |
|---|---|---|
| portal.test | DNS:portal.test | Sí |
| PORTAL.TEST | DNS:portal.test | Sí, DNS insensible a mayúsculas ASCII |
| api.portal.test | DNS:*.portal.test | Sí, una etiqueta |
| portal.test | DNS:*.portal.test | No |
| a.b.portal.test | DNS:*.portal.test | No |
| badportal.test | DNS:*.portal.test | No |
| 127.0.0.1 (literal) | DNS:127.0.0.1 | No |
| 127.0.0.1 (literal) | IP:127.0.0.1 | Sí |
| ::1 | IP:127.0.0.1 | No |

No trates coincidencias de identidad como expresiones regulares: un '*' solo puede representar la etiqueta completa más a la izquierda cuando el protocolo admite comodines. Para nombres internacionalizados usa un tratamiento IDNA especificado por el perfil y una biblioteca mantenida, con conversión A-label consistente; no hagas coincidencias ingenuas de Unicode ni transliteración. El modelo de práctica rechaza Unicode, etiquetas inválidas y comodines parciales; no implementa IDNA completo ni todas las reglas de aplicaciones. Los comodines además amplían impacto de pérdida de clave y alcance operativo. Un certificado para varios SAN comparte la misma clave y ventana de rotación.

## Tres nombres en una conexión

Al abrir una conexión a una IP, el destino TCP selecciona un host de red. El SNI en ClientHello informa al servidor qué nombre solicita el cliente (para elegir certificado), y el encabezado HTTP Host o :authority identifica el destino de aplicación. El nombre de referencia que valida TLS debe derivarse del destino lógico esperado, no del SNI recibido, y el proxy debe verificar la autoridad y las rutas de negocio. Estos valores pueden coincidir normalmente, pero no son intercambiables.

Caso: portal.test y api.test están en la misma IP. La conexión TCP no diferencia sus certificados; SNI sí permite seleccionarlos. La hoja de portal.test no sirve para api.test sin un SAN apropiado. En el caso de nuestro servidor local, no hay DNS real: curl recibe una asociación local explícita con --resolve y mantiene portal.test como nombre verificado. No se cambia /etc/hosts ni se agrega confianza del sistema.

La autenticación por certificado de cliente es un problema diferente: la identidad de servicio del servidor no define qué cuenta, tenant o recurso puede ver el cliente. Puedes emitir una URI en el SAN del cliente como identificador interno y mapearla a un principal y política. Esa autorización es externa al algoritmo genérico de verificación de hostname. La lección 13 explica el caso.

## Fallos operativos

- DNS y conectividad funcionan, pero hay nombre incorrecto: comprobar qué URL usa la aplicación y qué SAN presenta la hoja.
- Funciona por nombre pero no por IP: coherente con certificado que contiene solo DNS-ID. No deshabilitar hostname checking.
- Funciona un subdominio, falla el siguiente nivel: revisar el alcance de wildcard.
- La web abre en navegador pero la conexión backend falla: validar nombre lógico del upstream e independiente almacén de confianza; no asumir que el navegador representa el cliente de aplicación.
- Un certificado firmado para el dominio acredita control conforme a la política de la CA, no la legitimidad de un negocio o cada operación del sitio.

## Laboratorio

[Laboratorio E](laboratorios/E-nombres.md) contiene una comparación limitada y casos negativos. Ejecútalo y modifica la referencia, no la comprobación. Contrasta con [D](laboratorios/D-cadena.md) y [O](laboratorios/O-https.md), que usan validación real. Haz una tabla del resultado esperado y observado para los nueve casos anteriores. Aclara qué resultados provienen del modelo y cuáles de una biblioteca TLS.

Siguiente: [revocación](07-revocacion.md).
