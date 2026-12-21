# Registro técnico — pruebas del módulo 19

[Índice](README.md) · Fecha editorial 21-12-2026.

## Entorno y alcance

CPython 3.12.16, Node 24.24.0, FastAPI 0.141.1, Starlette 1.6.0, HTTPX 0.28.1, Pydantic 2.13.4. No se instalaron componentes. Prácticas locales, sin red, sockets, credenciales reales ni despliegue. Todos los destinos son fixtures; ninguna prueba exige navegador conectado, DNS real ni base de datos. Ejemplo de almacenamiento temporal creado y eliminado por el propio programa. El JavaScript usa nodos mock y el parser URL nativo de Node; no un navegador. Se constató ausencia de navegador ejecutable apropiado; no se afirma prueba Playwright o Chromium.

## Reproducción y resultados

```bash
python3 -B -m unittest discover -s tests -q
node --test frontend/dom.test.mjs
python3 -B codigo/api_aula.py
python3 -B codigo/integrador.py
```

- Python: 178 métodos ejecutados, 178 aprobados, cero fallos/error/saltos. Tres métodos de matriz comprueban 95 subcasos (32 acceso, 36 CSRF/petición, 27 CORS), no se suman al total.
- Node: 9 pruebas, 9 aprobadas, 0 fallos.
- 27 programas Python y un programa JavaScript, 28 laboratorios. 128 comandos del anexo A y 66 consultas del B ejecutados. C contiene 54 referencias no ejecutadas; D, 22 verificaciones de navegador no ejecutadas; E, 50 recetas.
- ASGI en memoria: 14 solicitudes reales al framework por HTTPX ASGITransport, sin sockets/TLS ni navegador. Actor en header de fixture no autentica persona real. Orden de estados: 200,404,403,403,422,422,413,200,200,200,200,200,200,400. La prueba comprueba ausencia de cambio tras denegaciones, actualización permitida, independencia del objeto B, descarga y CORS preflight. Ver [instantánea](fixtures/asgi.json).
- Almacén privado local: 17 bytes, identificador generado, modo 0600 en sistema de aula, SHA-256 c9c686f68646bfeceb4c018aa482d11680ef47d16cc2dd977b49afcecdf1c230, temporal eliminado. Carga de aula acotada a 4096 bytes; [práctica](laboratorios/L13-carga.md); estado CUARENTENA. ZIP de 231 bytes y dos miembros esperados; no extracción ni ejecución. AV/CDR no ejecutados.
- CSP, cookies, autorizaciones, capacidades y límites son verificaciones de código/modelo donde se indica. El HMAC y SHA-256 son operaciones reales sobre datos locales, keys/nonces efímeros no publicados; no hay servicio de tokens productivo.
- Integrador: 14 PASA_LOCAL de 20; seis NO_EJECUTADO. Gate PENDIENTE. [Instantánea](fixtures/controles.json). PASA_LOCAL incluye modelos declarativos, no acredita ASVS ni seguridad operacional.

## Controles pendientes

| Control | Evidencia no realizada |
|---|---|
| navegador_csp | Enforcement y compatibilidad real de navegador |
| navegador_csrf_cookies | Semántica de cookies y política de navegador |
| egreso_dns_tls_real | Resolución, conexión efectiva, TLS y firewall de egreso |
| av_cdr_real | Motor, aislamiento, identidad del dictamen y workflow |
| auth_sesion_real | Identidad, sesión, expiración, revocación en despliegue |
| almacen_produccion | Aislamiento, concurrencia, lifecycle, rotación, recuperación, revocación |

No se verificaron PostgreSQL/RLS, Odoo, Next.js desplegado, CDN, proxy productivo, RAG real, LLM, Office/PDF parsers ni red real. Las guías no sustituyen esas pruebas. No se certifica una aplicación productiva.
