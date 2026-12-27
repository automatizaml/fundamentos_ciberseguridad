# 09 · TLS real, PKI y gestión de certificados

TLS entrega confidencialidad e integridad de transporte y autenticación del servidor cuando se valida cadena, nombre, fecha y confianza. No significa que el usuario tenga autorización. El proxy termina TLS y puede ver texto plano; los hops posteriores necesitan controles apropiados. Un certificado de servidor no equivale a firma electrónica avanzada de un documento.

En app/tls_lab.py se crea CA efímera y un certificado de servidor con SAN localhost, lab.test y 127.0.0.1; la clave CA no se escribe en disco; certificados de duración corta, clave de servidor 0600. Se confía la CA sólo en el cliente mediante SSLContext, sin instalarla globalmente. La prueba test_loopback arranca Uvicorn con socket preenlazado exclusivamente a loopback y puerto 0; comprueba éxito con CA correcta, rechazo sin ella. No usa verify=False ni curl -k.

~~~bash
python3 -m unittest discover -s tests -p test_loopback.py -v
~~~

Para staging con dominio propio, distinguir ACME, DNS/HTTP challenge, protección de cuenta, renovación, monitor de expiración, prueba de reinicio/reload y verificación de cadena. El certificado del aula no sirve para dominio real (SAN y confianza); no se solicita certificado externo. Si proxy y aplicación están en hosts distintos, cifrar/autenticar ese tramo, no asumir que HTTP interno es seguro para toda arquitectura.

Referencia [R1003](referencia/fuentes.md#r1003). Ver [módulo 11](../11-pki-tls/README.md).
