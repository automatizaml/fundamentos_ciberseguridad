# Anexo B — Oráculos y consultas específicas

[Índice](../README.md)

Ejecutados desde raíz del módulo con CPython 3.12.16 y Node 24.24.0; FastAPI/Starlette/HTTPX en 27/28. Sin red, sockets, servicios o datos reales. Sólo código propio y fixtures; ASGI en memoria; directorio temporal propio para almacenamiento. No se ejecutó browser. Extractos de salidas largas. Los filtros unittest reportan al menos un método.

## Observaciones sobre mecanismos aislados

| N.º | Comando | Resultado observado | Finalidad |
|---:|---|---|---|
| 1 | `PYTHONPATH=codigo python3 -B -c 'from origen import origen; print(origen('"'"'https://portal.lab.test'"'"'))'` | `('https', 'portal.lab.test', 443)` | Tupla origen fija |
| 2 | `PYTHONPATH=codigo python3 -B -c 'from origen import origen; print(origen('"'"'https://portal.lab.test:8443'"'"'))'` | `('https', 'portal.lab.test', 8443)` | Puerto distinto |
| 3 | `PYTHONPATH=codigo python3 -B -c 'from origen import mismo; print(mismo('"'"'https://portal.lab.test'"'"','"'"'https://api.lab.test'"'"'))'` | `False` | Host distinto |
| 4 | `PYTHONPATH=codigo python3 -B -c 'from html_seguro import render; print(render('"'"'A & B'"'"'))'` | `<p title="A &amp; B">A &amp; B</p>` | Escape HTML |
| 5 | `PYTHONPATH=codigo python3 -B -c 'from html_seguro import ejemplo; print(ejemplo()['"'"'tags'"'"'])'` | `['p']` | Tokens starttag |
| 6 | `PYTHONPATH=codigo python3 -B -c 'from html_seguro import ejemplo; print(ejemplo()['"'"'texto'"'"'])'` | `Informe <Q1> & "Marco"` | Texto literal |
| 7 | `PYTHONPATH=codigo python3 -B -c 'from html_seguro import ejemplo; print(ejemplo()['"'"'atributos'"'"'])'` | `[('title', 'Informe <Q1> & "Marco"')]` | Atributo recuperado |
| 8 | `PYTHONPATH=codigo python3 -B -c 'from enlaces import destino; print(destino('"'"'inicio'"'"'))'` | `/portal` | Ruta interna |
| 9 | `PYTHONPATH=codigo python3 -B -c 'from enlaces import destino; print(destino('"'"'ayuda'"'"'))'` | `/portal/ayuda` | Ruta de ayuda |
| 10 | `PYTHONPATH=codigo python3 -B -c 'from rico import render; print(render([{'"'"'tipo'"'"':'"'"'parrafo'"'"','"'"'texto'"'"':'"'"'<anexo>'"'"'}]))'` | `<p>&lt;anexo&gt;</p>` | Bloque de texto seguro |
| 11 | `PYTHONPATH=codigo python3 -B -c 'from rico import render; print(render([{'"'"'tipo'"'"':'"'"'fuerte'"'"','"'"'texto'"'"':'"'"'A & B'"'"'}]))'` | `<strong>A &amp; B</strong>` | Bloque destacado |
| 12 | `PYTHONPATH=codigo python3 -B -c 'from csp import estatica; print(estatica())'` | `default-src 'none'; base-uri 'none'; object-src 'none'; frame-ancestors 'none'; form-action 'self'; style-src 'self'; img-src 'self'` | Política estática |
| 13 | `PYTHONPATH=codigo python3 -B -c 'from csp import ejemplo; print(ejemplo()['"'"'nonce_longitud'"'"'])'` | `32` | Longitud nonce sin valor |
| 14 | `PYTHONPATH=codigo python3 -B -c 'from csp import ejemplo; print(ejemplo()['"'"'vinculado'"'"'])'` | `True` | Vínculo nonce/cabecera |
| 15 | `PYTHONPATH=codigo python3 -B -c 'from csp import ejemplo; print(ejemplo()['"'"'repetido'"'"'])'` | `False` | Nonce distinto (azar) |
| 16 | `PYTHONPATH=codigo python3 -B -c 'from cookies import revisar,BASE; print(revisar({**BASE,'"'"'path'"'"':'"'"'/portal'"'"'}))'` | `['path']` | Path fuera de baseline |
| 17 | `PYTHONPATH=codigo python3 -B -c 'from cookies import revisar,BASE; print(revisar({**BASE,'"'"'http_only'"'"':False}))'` | `['http_only']` | HttpOnly |
| 18 | `PYTHONPATH=codigo python3 -B -c 'from cookies import revisar,BASE; print(revisar({**BASE,'"'"'max_age'"'"':901}))'` | `['max_age']` | Duración fuera de modelo |
| 19 | `PYTHONPATH=codigo python3 -B -c 'from csrf import ejemplo; print(ejemplo()['"'"'otra'"'"'])'` | `False` | Token de otra sesión |
| 20 | `PYTHONPATH=codigo python3 -B -c 'from csrf import ejemplo; print(ejemplo()['"'"'revocado'"'"'])'` | `False` | Token revocado |
| 21 | `PYTHONPATH=codigo python3 -B -c 'from peticion import autorizar,ORIGEN; print(autorizar('"'"'POST'"'"',ORIGEN,None,'"'"'application/json'"'"',True))'` | `True` | Fetch ausente con origen y token |
| 22 | `PYTHONPATH=codigo python3 -B -c 'from peticion import autorizar,ORIGEN; print(autorizar('"'"'POST'"'"',ORIGEN,'"'"'same-origin'"'"','"'"'text/plain'"'"',True))'` | `False` | Tipo no aceptado |
| 23 | `PYTHONPATH=codigo python3 -B -c 'from cors import preflight,ORIGEN; print(preflight(ORIGEN,'"'"'GET'"'"',())['"'"'Vary'"'"'])'` | `Origin, Access-Control-Request-Method, Access-Control-Request-Headers` | Vary del modelo |
| 24 | `PYTHONPATH=codigo python3 -B -c 'from cors import preflight,ORIGEN; print(preflight(ORIGEN,'"'"'POST'"'"',('"'"'X-Otro'"'"',)))'` | `{}` | Header no reconocido |
| 25 | `PYTHONPATH=codigo python3 -B -c 'from egress import plan; print(plan('"'"'catalogo'"'"',('"'"'2001:db8::10'"'"',)))'` | `{'host': 'catalogo.lab.test', 'puerto': 443, 'ruta': '/v1/estado', 'ips': ('2001:db8::10',), 'red': 'NO_CONECTAR_FIXTURE'}` | Fixture IPv6 documental, sin red |
| 26 | `PYTHONPATH=codigo python3 -B -c 'from egress import plan; print(plan('"'"'catalogo'"'"',('"'"'192.0.2.10'"'"','"'"'192.0.2.20'"'"')))'` | `None` | Respuesta mixta denegada |
| 27 | `PYTHONPATH=codigo python3 -B -c 'from egress import plan; print(plan('"'"'estado'"'"',('"'"'192.0.2.20'"'"',)))'` | `{'host': 'estado.lab.test', 'puerto': 443, 'ruta': '/v1/estado', 'ips': ('192.0.2.20',), 'red': 'NO_CONECTAR_FIXTURE'}` | Otro servicio documental predefinido |
| 28 | `PYTHONPATH=codigo python3 -B -c 'from salida import aceptar; print(aceptar(200,'"'"'application/json'"'"',4096,1500,0))'` | `True` | Presupuesto en frontera |
| 29 | `PYTHONPATH=codigo python3 -B -c 'from salida import aceptar; print(aceptar(200,'"'"'application/json'"'"',4096,1501,0))'` | `False` | Plazo excedido |
| 30 | `PYTHONPATH=codigo python3 -B -c 'from carga import ejemplo; print(ejemplo()['"'"'sha256'"'"'])'` | `8b5b58638e75beface88a9e87d7ae6e41d837f88908e605bfed148f8c998f56b` | Digest del texto de aula |
| 31 | `PYTHONPATH=codigo python3 -B -c 'from carga import ejemplo; print(ejemplo()['"'"'estado'"'"'])'` | `CUARENTENA` | Cuarentena |
| 32 | `PYTHONPATH=codigo python3 -B -c 'from carga import recibir; import io; print(recibir(io.BytesIO(b'"'"'x'"'"'*4096),'"'"'text/plain'"'"')['"'"'bytes'"'"'])'` | `4096` | Bytes límite |
| 33 | `PYTHONPATH=codigo python3 -B -c 'from almacen import ejemplo; print(ejemplo()['"'"'privado'"'"'])'` | `True` | Modo POSIX efímero |
| 34 | `PYTHONPATH=codigo python3 -B -c 'from almacen import ejemplo; print(ejemplo()['"'"'longitud_id'"'"'])'` | `36` | Longitud identificador servidor |
| 35 | `PYTHONPATH=codigo python3 -B -c 'from archivo_zip import ejemplo; print(ejemplo()['"'"'bytes'"'"'])'` | `231` | ZIP en memoria, bytes |
| 36 | `PYTHONPATH=codigo python3 -B -c 'from archivo_zip import ejemplo; print(ejemplo()['"'"'miembros'"'"'])'` | `['documento.txt', 'indice.txt']` | Nombres cerrados |
| 37 | `PYTHONPATH=codigo python3 -B -c 'from archivo_zip import construir,inspeccionar; print(inspeccionar(construir({'"'"'documento.txt'"'"':b'"'"'aula'"'"'})))'` | `{'documento.txt': 'ab4e5dc87a2edbd60a43c3402a4ebcdbf7e123e92de5ca6493411e65a38e85a6'}` | Hash de miembro |
| 38 | `PYTHONPATH=codigo python3 -B -c 'from cuarentena import ejemplo; print(ejemplo()['"'"'distinto'"'"'])'` | `ARTEFACTO_DISTINTO` | Revisión no reutilizable |
| 39 | `PYTHONPATH=codigo python3 -B -c 'from cuarentena import ejemplo; print(ejemplo()['"'"'sin_revision'"'"'])'` | `PENDIENTE` | Evidencia ausente |
| 40 | `PYTHONPATH=codigo python3 -B -c 'from acceso import obtener,dto; print(dto(obtener('"'"'ana'"'"','"'"'A'"'"',2,'"'"'leer'"'"')))'` | `{'id': 2, 'titulo': 'Reservado A', 'estado': 'firmado'}` | Autor puede leer firmado |
| 41 | `PYTHONPATH=codigo python3 -B -c 'from acceso import obtener,dto; print(dto(obtener('"'"'leo'"'"','"'"'A'"'"',2,'"'"'leer'"'"')))'` | `None` | Lector sin ACL denegado |
| 42 | `PYTHONPATH=codigo python3 -B -c 'from acceso import obtener,dto; print(dto(obtener('"'"'ana'"'"','"'"'A'"'"',2,'"'"'editar'"'"')))'` | `None` | Firmado no editable |
| 43 | `PYTHONPATH=codigo python3 -B -c 'from acceso import obtener,dto; print(dto(obtener('"'"'rev'"'"','"'"'A'"'"',1,'"'"'leer'"'"')))'` | `None` | Revocado |
| 44 | `PYTHONPATH=codigo python3 -B -c 'from propiedades import editar; print(editar('"'"'ana'"'"','"'"'A'"'"',1,{'"'"'titulo'"'"':'"'"'Aula'"'"'}))'` | `{'id': 1, 'titulo': 'Aula', 'estado': 'borrador'}` | DTO nuevo |
| 45 | `PYTHONPATH=codigo python3 -B -c 'from propiedades import editar; print(editar('"'"'leo'"'"','"'"'A'"'"',1,{'"'"'titulo'"'"':'"'"'Aula'"'"'}))'` | `None` | Lector no escribe |
| 46 | `PYTHONPATH=codigo python3 -B -c 'from descarga import entregar; print(entregar('"'"'ana'"'"','"'"'A'"'"',1)[1])'` | `{'Content-Type': 'application/octet-stream', 'Content-Disposition': 'attachment; filename="documento-1.bin"', 'X-Content-Type-Options': 'nosniff', 'Cache-Control': 'private, no-store'}` | Headers descarga propia |
| 47 | `PYTHONPATH=codigo python3 -B -c 'from descarga import entregar; print(entregar('"'"'ana'"'"','"'"'B'"'"',1)[0])'` | `404` | 404 ajeno |
| 48 | `PYTHONPATH=codigo python3 -B -c 'from descarga import entregar; print(len(entregar('"'"'ana'"'"','"'"'B'"'"',1)[2]))'` | `0` | Cuerpo ajeno vacío |
| 49 | `PYTHONPATH=codigo python3 -B -c 'from cache import ejemplo; print(ejemplo()['"'"'restantes'"'"'])'` | `1` | Invalidación propia |
| 50 | `PYTHONPATH=codigo python3 -B -c 'from cache import ejemplo; print(ejemplo()['"'"'otro'"'"'])'` | `None` | No reutiliza otro ámbito |
| 51 | `PYTHONPATH=codigo python3 -B -c 'from enlace_temporal import ejemplo; print(ejemplo()['"'"'repetido'"'"'])'` | `False` | Consumo único secuencial |
| 52 | `PYTHONPATH=codigo python3 -B -c 'from mensajes import ejemplo; print(ejemplo()['"'"'otra_ventana'"'"'])'` | `None` | Fuente distinta |
| 53 | `PYTHONPATH=codigo python3 -B -c 'from cabeceras import ejemplo; print(ejemplo()['"'"'sin_csp'"'"'])'` | `['Content-Security-Policy']` | Falta CSP |
| 54 | `PYTHONPATH=codigo python3 -B -c 'from limites import admitir; print(admitir(4096,3,1500,10))'` | `True` | Límites admitidos |
| 55 | `PYTHONPATH=codigo python3 -B -c 'from limites import admitir; print(admitir(4096,3,1500,11))'` | `False` | Cuota excedida |
| 56 | `PYTHONPATH=codigo python3 -B -c 'from rag import herramienta; print(herramienta('"'"'leo'"'"','"'"'A'"'"',{'"'"'accion'"'"':'"'"'resumen'"'"','"'"'id'"'"':2}))'` | `None` | ACL en herramienta |
| 57 | `PYTHONPATH=codigo python3 -B -c 'from auditoria import ejemplo; import json; print(sorted(json.loads(ejemplo())))'` | `['accion', 'actor', 'correlacion', 'resultado', 'tenant']` | Campos mínimos |
| 58 | `PYTHONPATH=codigo python3 -B -c 'from api_aula import ejemplo; print(ejemplo()['"'"'estados'"'"'])'` | `[200, 404, 403, 403, 422, 422, 413, 200, 200, 200, 200, 200, 200, 400]` | 14 estados ASGI |
| 59 | `PYTHONPATH=codigo python3 -B -c 'from api_aula import ejemplo; print(ejemplo()['"'"'intacto'"'"'])'` | `True` | Efecto de rechazo |
| 60 | `PYTHONPATH=codigo python3 -B -c 'from api_aula import ejemplo; print(ejemplo()['"'"'B'"'"'])'` | `{'id': 1, 'titulo': 'Contrato B', 'estado': 'borrador'}` | Otra empresa intacta |
| 61 | `PYTHONPATH=codigo python3 -B -c 'from api_aula import ejemplo; print(ejemplo()['"'"'cors_ajeno'"'"'])'` | `True` | Sin ACAO ajeno |
| 62 | `PYTHONPATH=codigo python3 -B -c 'from api_aula import ejemplo; print(ejemplo()['"'"'dto'"'"'])'` | `['estado', 'id', 'titulo']` | Claves exactas |
| 63 | `PYTHONPATH=codigo python3 -B -c 'from api_aula import ejemplo; print(ejemplo()['"'"'descarga_attachment'"'"'])'` | `True` | Attachment observado |
| 64 | `PYTHONPATH=codigo python3 -B -c 'from integrador import ejecutar; print(ejecutar()['"'"'locales_pasan'"'"'])'` | `14` | 14 controles locales |
| 65 | `PYTHONPATH=codigo python3 -B -c 'from integrador import ejecutar; print(ejecutar()['"'"'gate'"'"'])'` | `PENDIENTE` | Gate pendiente |
| 66 | `PYTHONPATH=codigo python3 -B -c 'from integrador import ejecutar; print(sorted(k for k,v in ejecutar()['"'"'controles'"'"'].items() if v=='"'"'NO_EJECUTADO'"'"'))'` | `['almacen_produccion', 'auth_sesion_real', 'av_cdr_real', 'egreso_dns_tls_real', 'navegador_csp', 'navegador_csrf_cookies']` | Seis pendientes |

**Total: 66 comandos distintos con salida 0.** No son 66 controles independientes; se reutilizan modelos y fixtures.
