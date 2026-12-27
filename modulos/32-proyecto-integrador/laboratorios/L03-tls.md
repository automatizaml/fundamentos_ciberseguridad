# L03-tls · TLS loopback verificado

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../09-dns-tls-pki.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k tls_verified_api -v
~~~

## Interpretar resultados

**Oráculo:** CA propia conecta; CA por defecto rechaza; sesión revocada devuelve 401.

test_loopback reserva 127.0.0.1:0, genera cert con SAN, usa SSLContext y cierra thread. No publica certificado ni instala CA global.

## Extensión de práctica
Explica en qué momento se autentica servidor y en cuál usuario. Diseña test de hostname distinto sin desactivar verify.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
