# Anexo A — Comandos ejecutados: programas y regresión

[Índice](../README.md)

Ejecutados desde raíz del módulo con CPython 3.12.16 y Node 24.24.0; FastAPI/Starlette/HTTPX en 27/28. Sin red, sockets, servicios o datos reales. Sólo código propio y fixtures; ASGI en memoria; directorio temporal propio para almacenamiento. No se ejecutó browser. Extractos de salidas largas. Los filtros unittest reportan al menos un método.

## Programas de aula

| N.º | Comando | Resultado observado | Finalidad |
|---:|---|---|---|
| 1 | `python3 -B codigo/acceso.py` | `{'propio': {'id': 1, 'titulo': 'Contrato A', 'estado': 'borrador'}, 'otro_tenant': None, 'acl': None, 'lector_escribe': None}` | Demostración acceso |
| 2 | `python3 -B codigo/almacen.py` | `{'longitud_id': 36, 'bytes': 17, 'coincide': True, 'sha256': 'c9c686f68646bfeceb4c018aa482d11680ef47d16cc2dd977b49afcecdf1c230', 'privado': True, 'en_base': True}` | Demostración almacen |
| 3 | `python3 -B codigo/api_aula.py` | `{'estados': [200, 404, 403, 403, 422, 422, 413, 200, 200, 200, 200, 200, 200, 400], 'antes': {'id': 1, 'titulo': 'Contrato A', 'estado': 'borrador'}, 'intacto': True, 'despues': {'id': 1, 'titulo': 'Inf… (extracto)` | Demostración api_aula |
| 4 | `python3 -B codigo/archivo_zip.py` | `{'miembros': ['documento.txt', 'indice.txt'], 'bytes': 231, 'determinista': True, 'invalido': None}` | Demostración archivo_zip |
| 5 | `python3 -B codigo/auditoria.py` | `{"accion": "editar", "actor": "ana", "correlacion": 10, "resultado": "DENEGADO", "tenant": "A"}` | Demostración auditoria |
| 6 | `python3 -B codigo/cabeceras.py` | `{'base': [], 'sin_csp': ['Content-Security-Policy']}` | Demostración cabeceras |
| 7 | `python3 -B codigo/cache.py` | `{'a': {'id': 1, 'titulo': 'Contrato A', 'estado': 'borrador'}, 'b': {'id': 1, 'titulo': 'Contrato B', 'estado': 'borrador'}, 'otro': None, 'restantes': 1}` | Demostración cache |
| 8 | `python3 -B codigo/carga.py` | `{'bytes': 17, 'sha256': '8b5b58638e75beface88a9e87d7ae6e41d837f88908e605bfed148f8c998f56b', 'tipo': 'text/plain', 'estado': 'CUARENTENA'}` | Demostración carga |
| 9 | `python3 -B codigo/cookies.py` | `{'base': [], 'defecto': ['secure', 'domain']}` | Demostración cookies |
| 10 | `python3 -B codigo/cors.py` | `{'permitido': True, 'otro': False, 'metodo': False, 'header': False}` | Demostración cors |
| 11 | `python3 -B codigo/csp.py` | `{'estatica': "default-src 'none'; base-uri 'none'; object-src 'none'; frame-ancestors 'none'; form-action 'self'; style-src 'self'; img-src 'self'", 'nonce_longitud': 32, 'vinculado': True, 'repetido': … (extracto)` | Demostración csp |
| 12 | `python3 -B codigo/csrf.py` | `{'propio': True, 'otra': False, 'ausente': False, 'revocado': False}` | Demostración csrf |
| 13 | `python3 -B codigo/cuarentena.py` | `{'valido': 'APTO_MODELO', 'distinto': 'ARTEFACTO_DISTINTO', 'sin_revision': 'PENDIENTE'}` | Demostración cuarentena |
| 14 | `python3 -B codigo/descarga.py` | `{'status': 200, 'cabeceras': {'Content-Type': 'application/octet-stream', 'Content-Disposition': 'attachment; filename="documento-1.bin"', 'X-Content-Type-Options': 'nosniff', 'Cache-Control': 'private,… (extracto)` | Demostración descarga |
| 15 | `python3 -B codigo/egress.py` | `{'valido': {'host': 'catalogo.lab.test', 'puerto': 443, 'ruta': '/v1/estado', 'ips': ('192.0.2.10',), 'red': 'NO_CONECTAR_FIXTURE'}, 'otro': None, 'sin_respuesta': None}` | Demostración egress |
| 16 | `python3 -B codigo/enlace_temporal.py` | `{'otro': False, 'propio': True, 'repetido': False}` | Demostración enlace_temporal |
| 17 | `python3 -B codigo/enlaces.py` | `{'inicio': '/portal', 'documentos': '/portal/documentos', 'ayuda': '/portal/ayuda'}` | Demostración enlaces |
| 18 | `python3 -B codigo/html_seguro.py` | `{'html': '<p title="Informe &lt;Q1&gt; &amp; &quot;Marco&quot;">Informe &lt;Q1&gt; &amp; &quot;Marco&quot;</p>', 'tags': ['p'], 'texto': 'Informe <Q1> & "Marco"', 'atributos': [('title', 'Informe <Q1> & "Marco"')]}` | Demostración html_seguro |
| 19 | `python3 -B codigo/integrador.py` | `{'controles': {'html': 'PASA_LOCAL', 'bloques': 'PASA_LOCAL', 'csrf_token': 'PASA_LOCAL', 'contrato_peticion': 'PASA_LOCAL', 'cors_modelo': 'PASA_LOCAL', 'egreso_modelo': 'PASA_LOCAL', 'carga': 'PASA_LO… (extracto)` | Demostración integrador |
| 20 | `python3 -B codigo/limites.py` | `{'borde': True, 'bytes': False, 'solicitudes': False}` | Demostración limites |
| 21 | `python3 -B codigo/mensajes.py` | `{'ok': {'tipo': 'visor-listo', 'id': 1}, 'otro_origen': None, 'otra_ventana': None}` | Demostración mensajes |
| 22 | `python3 -B codigo/origen.py` | `{'igual': True, 'otro_host': False, 'otro_puerto': False}` | Demostración origen |
| 23 | `python3 -B codigo/peticion.py` | `{'permitida': True, 'otro_origen': False, 'sin_token': False, 'get': False}` | Demostración peticion |
| 24 | `python3 -B codigo/propiedades.py` | `{'propio': {'id': 1, 'titulo': 'Nuevo título', 'estado': 'borrador'}, 'lector': None}` | Demostración propiedades |
| 25 | `python3 -B codigo/rag.py` | `{'propio': {'id': 1, 'titulo': 'Contrato A', 'estado': 'borrador'}, 'ajeno': None, 'otra_accion': None}` | Demostración rag |
| 26 | `python3 -B codigo/rico.py` | `<strong>Contrato A &amp; B</strong><p>&lt;anexo&gt;</p>` | Demostración rico |
| 27 | `python3 -B codigo/salida.py` | `{'ok': True, 'redirect': False, 'grande': False}` | Demostración salida |
| 28 | `node frontend/dom.mjs` | `{"texto":"Informe <Q1> & cierre","enlace":"/portal/documentos","mismo":false}` | Contrato JS y URL parser |

## Prácticas guiadas

| N.º | Comando | Resultado observado | Finalidad |
|---:|---|---|---|
| 29 | `PYTHONPATH=codigo python3 -B -c 'import origen as m; assert m.mismo('"'"'https://portal.lab.test'"'"','"'"'https://portal.lab.test'"'"'); assert not m.mismo('"'"'https://portal.lab.test'"'"','"'"'https://api.lab.test'"'"'); assert not m.mismo('"'"'https://portal.lab.test'"'"','"'"'https://portal.lab.test:8443'"'"'); print('"'"'esquema, host y puerto'"'"')'` | `esquema, host y puerto` | L01-origen · oráculo adicional |
| 30 | `PYTHONPATH=codigo python3 -B -c 'import html_seguro as m; s='"'"'Informe <Q1> & "Marco"'"'"'; r=m.observar(s); assert r['"'"'tags'"'"']==['"'"'p'"'"'] and r['"'"'texto'"'"']==s and r['"'"'atributos'"'"']==[('"'"'title'"'"',s)]; print('"'"'estructura y valor conservados'"'"')'` | `estructura y valor conservados` | L02-html_seguro · oráculo adicional |
| 31 | `node --input-type=module -e 'import assert from '"'"'node:assert/strict'"'"'; import {ponerTexto} from '"'"'./frontend/dom.mjs'"'"'; const n={textContent:'"'"''"'"'}; ponerTexto(n,'"'"'A & B'"'"'); assert.equal(n.textContent,'"'"'A & B'"'"'); console.log('"'"'texto asignado'"'"');'` | `texto asignado` | L03-dom · oráculo adicional |
| 32 | `PYTHONPATH=codigo python3 -B -c 'import enlaces as m; assert m.destino('"'"'documentos'"'"')=='"'"'/portal/documentos'"'"'; exec("try:\n m.destino('"'"'otro'"'"')\nexcept ValueError: print('"'"'destino no permitido'"'"')\nelse: raise AssertionError('"'"'denegación'"'"')")'` | `destino no permitido` | L04-enlaces · oráculo adicional |
| 33 | `PYTHONPATH=codigo python3 -B -c 'import rico as m; assert m.render([{'"'"'tipo'"'"':'"'"'enfasis'"'"','"'"'texto'"'"':'"'"'A & B'"'"'}])=='"'"'<em>A &amp; B</em>'"'"'; exec("try:\n m.render([{'"'"'tipo'"'"':'"'"'otro'"'"','"'"'texto'"'"':'"'"'aula'"'"'}])\nexcept ValueError: print('"'"'bloque no permitido'"'"')\nelse: raise AssertionError('"'"'denegación'"'"')")'` | `bloque no permitido` | L05-rico · oráculo adicional |
| 34 | `PYTHONPATH=codigo python3 -B -c 'import csp as m; n,p=m.dinamica(); n2,p2=m.dinamica(); assert n!=n2 and m.verificar(n,p) and not m.verificar(n,p2); print('"'"'nonce distinto y vínculo exacto; no se imprime'"'"')'` | `nonce distinto y vínculo exacto; no se imprime` | L06-csp · oráculo adicional |
| 35 | `PYTHONPATH=codigo python3 -B -c 'import cookies as m; assert not m.revisar(m.BASE); assert m.revisar({**m.BASE,'"'"'secure'"'"':False,'"'"'domain'"'"':'"'"'lab.test'"'"'})==['"'"'secure'"'"','"'"'domain'"'"']; print('"'"'contrato de atributos'"'"')'` | `contrato de atributos` | L07-cookies · oráculo adicional |
| 36 | `PYTHONPATH=codigo python3 -B -c 'import csrf as m; c=m.Tokens(); a=c.emitir('"'"'sesion-A'"'"'); c.emitir('"'"'sesion-B'"'"'); assert c.verificar('"'"'sesion-A'"'"',a) and not c.verificar('"'"'sesion-B'"'"',a); c.revocar('"'"'sesion-A'"'"'); assert not c.verificar('"'"'sesion-A'"'"',a); print('"'"'token vinculado y revocado'"'"')'` | `token vinculado y revocado` | L08-csrf · oráculo adicional |
| 37 | `PYTHONPATH=codigo python3 -B -c 'import peticion as m; assert m.autorizar('"'"'POST'"'"',m.ORIGEN,'"'"'same-origin'"'"','"'"'application/json'"'"',True); assert not m.autorizar('"'"'GET'"'"',m.ORIGEN,'"'"'same-origin'"'"','"'"'application/json'"'"',True); assert not m.autorizar('"'"'POST'"'"',m.ORIGEN,'"'"'cross-site'"'"','"'"'application/json'"'"',True); print('"'"'método y contexto'"'"')'` | `método y contexto` | L09-peticion · oráculo adicional |
| 38 | `PYTHONPATH=codigo python3 -B -c 'import cors as m; h=m.preflight(m.ORIGEN,'"'"'POST'"'"',('"'"'Content-Type'"'"','"'"'X-CSRF-Token'"'"')); assert h['"'"'Access-Control-Allow-Origin'"'"']==m.ORIGEN and '"'"'Origin'"'"' in h['"'"'Vary'"'"']; assert not m.preflight('"'"'https://otro.lab.test'"'"','"'"'POST'"'"',()); print('"'"'origen exacto y vary'"'"')'` | `origen exacto y vary` | L10-cors · oráculo adicional |
| 39 | `PYTHONPATH=codigo python3 -B -c 'import egress as m; assert m.plan('"'"'catalogo'"'"',('"'"'192.0.2.10'"'"','"'"'2001:db8::10'"'"'))['"'"'red'"'"']=='"'"'NO_CONECTAR_FIXTURE'"'"'; assert m.plan('"'"'catalogo'"'"',('"'"'192.0.2.10'"'"','"'"'192.0.2.20'"'"')) is None; print('"'"'conjunto cerrado; sin DNS ni red'"'"')'` | `conjunto cerrado; sin DNS ni red` | L11-egress · oráculo adicional |
| 40 | `PYTHONPATH=codigo python3 -B -c 'import salida as m; assert m.aceptar(200,'"'"'application/json'"'"',4096,1500,0); assert not m.aceptar(200,'"'"'application/json'"'"',4097,1500,0); assert not m.aceptar(302,'"'"'application/json'"'"',12,50,1); print('"'"'límites y redirección denegada'"'"')'` | `límites y redirección denegada` | L12-salida · oráculo adicional |
| 41 | `PYTHONPATH=codigo python3 -B -c 'import carga as m; import io; r=m.recibir(io.BytesIO(b'"'"'x'"'"'*4096),'"'"'text/plain'"'"'); assert r['"'"'bytes'"'"']==4096 and r['"'"'estado'"'"']=='"'"'CUARENTENA'"'"'; exec("try:\n m.recibir(io.BytesIO(b'"'"'x'"'"'*4097),'"'"'text/plain'"'"')\nexcept ValueError: print('"'"'límite exacto'"'"')\nelse: raise AssertionError('"'"'denegación'"'"')")'` | `límite exacto` | L13-carga · oráculo adicional |
| 42 | `PYTHONPATH=codigo python3 -B -c 'import almacen as m; import hashlib; r=m.guardar(b'"'"'aula'"'"'); assert r['"'"'coincide'"'"'] and r['"'"'en_base'"'"'] and r['"'"'privado'"'"']; assert r['"'"'sha256'"'"']==hashlib.sha256(b'"'"'aula'"'"').hexdigest(); print('"'"'almacén temporal propio y digest'"'"')'` | `almacén temporal propio y digest` | L14-almacen · oráculo adicional |
| 43 | `PYTHONPATH=codigo python3 -B -c 'import archivo_zip as m; b=m.construir({'"'"'documento.txt'"'"':b'"'"'aula'"'"','"'"'indice.txt'"'"':b'"'"'1'"'"'}); assert sorted(m.inspeccionar(b))==['"'"'documento.txt'"'"','"'"'indice.txt'"'"']; assert m.inspeccionar(b[:-10]) is None; print('"'"'miembros y truncado'"'"')'` | `miembros y truncado` | L15-archivo_zip · oráculo adicional |
| 44 | `PYTHONPATH=codigo python3 -B -c 'import cuarentena as m; import hashlib; b=b'"'"'aula'"'"'; r=m.Revision(hashlib.sha256(b).hexdigest(),'"'"'scanner-fixture-v1'"'"','"'"'LIMPIO_MODELO'"'"'); assert m.evaluar(b,r,True)=='"'"'APTO_MODELO'"'"' and m.evaluar(b,None,True)=='"'"'PENDIENTE'"'"' and m.evaluar(b'"'"'otro'"'"',r,True)=='"'"'ARTEFACTO_DISTINTO'"'"'; print('"'"'evidencia por digest'"'"')'` | `evidencia por digest` | L16-cuarentena · oráculo adicional |
| 45 | `PYTHONPATH=codigo python3 -B -c 'import acceso as m; assert m.obtener('"'"'ana'"'"','"'"'A'"'"',1,'"'"'leer'"'"') is not None; assert m.obtener('"'"'ana'"'"','"'"'B'"'"',1,'"'"'leer'"'"') is None; assert m.obtener('"'"'leo'"'"','"'"'A'"'"',2,'"'"'leer'"'"') is None; assert m.obtener('"'"'rev'"'"','"'"'A'"'"',1,'"'"'leer'"'"') is None; print('"'"'ámbito, ACL y revocación'"'"')'` | `ámbito, ACL y revocación` | L17-acceso · oráculo adicional |
| 46 | `PYTHONPATH=codigo python3 -B -c 'import propiedades as m; assert m.editar('"'"'ana'"'"','"'"'A'"'"',1,{'"'"'titulo'"'"':'"'"'Nuevo'"'"'})['"'"'titulo'"'"']=='"'"'Nuevo'"'"'; exec("try:\n m.editar('"'"'ana'"'"','"'"'A'"'"',1,{'"'"'titulo'"'"':'"'"'Nuevo'"'"','"'"'estado'"'"':'"'"'firmado'"'"'})\nexcept ValueError: print('"'"'propiedad extra denegada'"'"')\nelse: raise AssertionError('"'"'denegación'"'"')")'` | `propiedad extra denegada` | L18-propiedades · oráculo adicional |
| 47 | `PYTHONPATH=codigo python3 -B -c 'import descarga as m; s,h,b=m.entregar('"'"'ana'"'"','"'"'A'"'"',1); assert s==200 and h['"'"'Content-Disposition'"'"']=='"'"'attachment; filename="documento-1.bin"'"'"' and bool(b); assert m.entregar('"'"'ana'"'"','"'"'B'"'"',1)==(404,{'"'"'Cache-Control'"'"':'"'"'no-store'"'"'},b'"'"''"'"'); print('"'"'attachment y denegación'"'"')'` | `attachment y denegación` | L19-descarga · oráculo adicional |
| 48 | `PYTHONPATH=codigo python3 -B -c 'import cache as m; c=m.Cache(); a=c.leer('"'"'ana'"'"','"'"'A'"'"',1,1); b=c.leer('"'"'bea'"'"','"'"'B'"'"',1,1); assert a!=b and c.leer('"'"'ana'"'"','"'"'B'"'"',1,1) is None; a['"'"'titulo'"'"']='"'"'otro'"'"'; assert c.leer('"'"'ana'"'"','"'"'A'"'"',1,1)['"'"'titulo'"'"']=='"'"'Contrato A'"'"'; print('"'"'ámbito y copia de DTO'"'"')'` | `ámbito y copia de DTO` | L20-cache · oráculo adicional |
| 49 | `PYTHONPATH=codigo python3 -B -c 'import enlace_temporal as m; v=m.Capacidades(); p,f=v.emitir('"'"'ana'"'"','"'"'A'"'"',1,100); assert not v.consumir(p,f,'"'"'bea'"'"',101); assert v.consumir(p,f,'"'"'ana'"'"',101); assert not v.consumir(p,f,'"'"'ana'"'"',102); print('"'"'consumo único secuencial; no token mostrado'"'"')'` | `consumo único secuencial; no token mostrado` | L21-enlace_temporal · oráculo adicional |
| 50 | `PYTHONPATH=codigo python3 -B -c 'import mensajes as m; f=object(); p={'"'"'tipo'"'"':'"'"'visor-listo'"'"','"'"'id'"'"':1}; assert m.recibir(m.ORIGEN,f,f,p)==p; assert m.recibir(m.ORIGEN,object(),f,p) is None; assert m.recibir(m.ORIGEN,None,None,p) is None; print('"'"'origen, fuente y contrato'"'"')'` | `origen, fuente y contrato` | L22-mensajes · oráculo adicional |
| 51 | `PYTHONPATH=codigo python3 -B -c 'import cabeceras as m; assert not m.revisar(m.BASE); assert m.revisar({k:v for k,v in m.BASE.items() if k!='"'"'Content-Security-Policy'"'"'})==['"'"'Content-Security-Policy'"'"']; print('"'"'baseline declarativa'"'"')'` | `baseline declarativa` | L23-cabeceras · oráculo adicional |
| 52 | `PYTHONPATH=codigo python3 -B -c 'import limites as m; assert m.admitir(4096,3,1500,10); assert not m.admitir(4096,3,1501,10); assert not m.admitir(4096,4,1500,10); print('"'"'fronteras de presupuesto'"'"')'` | `fronteras de presupuesto` | L24-limites · oráculo adicional |
| 53 | `PYTHONPATH=codigo python3 -B -c 'import rag as m; assert m.herramienta('"'"'ana'"'"','"'"'A'"'"',{'"'"'accion'"'"':'"'"'resumen'"'"','"'"'id'"'"':1})['"'"'titulo'"'"']=='"'"'Contrato A'"'"'; assert m.herramienta('"'"'ana'"'"','"'"'B'"'"',{'"'"'accion'"'"':'"'"'resumen'"'"','"'"'id'"'"':1}) is None; assert m.herramienta('"'"'ana'"'"','"'"'A'"'"',{'"'"'accion'"'"':'"'"'resumen'"'"','"'"'id'"'"':1,'"'"'tenant'"'"':'"'"'B'"'"'}) is None; print('"'"'contrato y ACL independiente del modelo'"'"')'` | `contrato y ACL independiente del modelo` | L25-rag · oráculo adicional |
| 54 | `PYTHONPATH=codigo python3 -B -c 'import auditoria as m; import json; r=json.loads(m.evento('"'"'ana'"'"','"'"'cargar'"'"','"'"'DENEGADO'"'"',1)); assert set(r)=={'"'"'actor'"'"','"'"'tenant'"'"','"'"'accion'"'"','"'"'resultado'"'"','"'"'correlacion'"'"'}; print('"'"'evento mínimo sin token ni archivo'"'"')'` | `evento mínimo sin token ni archivo` | L26-auditoria · oráculo adicional |
| 55 | `PYTHONPATH=codigo python3 -B -c 'import api_aula as m; r=m.ejemplo(); assert r['"'"'estados'"'"']==[200,404,403,403,422,422,413,200,200,200,200,200,200,400]; assert r['"'"'intacto'"'"'] and r['"'"'B'"'"']['"'"'titulo'"'"']=='"'"'Contrato B'"'"' and r['"'"'despues'"'"']['"'"'titulo'"'"']=='"'"'Informe <Q1> & cierre'"'"'; assert r['"'"'cors'"'"'] and r['"'"'cors_ajeno'"'"']; print('"'"'14 solicitudes ASGI y efecto verificado'"'"')'` | `14 solicitudes ASGI y efecto verificado` | L27-api_aula · oráculo adicional |
| 56 | `PYTHONPATH=codigo python3 -B -c 'import integrador as m; r=m.ejecutar(); assert r['"'"'locales_pasan'"'"']==14 and r['"'"'total'"'"']==20 and r['"'"'gate'"'"']=='"'"'PENDIENTE'"'"'; assert sum(x=='"'"'NO_EJECUTADO'"'"' for x in r['"'"'controles'"'"'].values())==6; print('"'"'14/20, seis pendientes'"'"')'` | `14/20, seis pendientes` | L28-integrador · oráculo adicional |

## Regresión por componente

| N.º | Comando | Resultado observado | Finalidad |
|---:|---|---|---|
| 57 | `python3 -B -m unittest discover -s tests -k ASGI -q` | `10 métodos · OK` | Pruebas de ASGI |
| 58 | `python3 -B -m unittest discover -s tests -k Integrador -q` | `5 métodos · OK` | Pruebas de Integrador |
| 59 | `python3 -B -m unittest discover -s tests -k Instantaneas -q` | `3 métodos · OK` | Pruebas de Instantaneas |
| 60 | `python3 -B -m unittest discover -s tests -k Origen -q` | `5 métodos · OK` | Pruebas de Origen |
| 61 | `python3 -B -m unittest discover -s tests -k HTML -q` | `6 métodos · OK` | Pruebas de HTML |
| 62 | `python3 -B -m unittest discover -s tests -k Enlaces -q` | `4 métodos · OK` | Pruebas de Enlaces |
| 63 | `python3 -B -m unittest discover -s tests -k Rico -q` | `5 métodos · OK` | Pruebas de Rico |
| 64 | `python3 -B -m unittest discover -s tests -k CSP -q` | `6 métodos · OK` | Pruebas de CSP |
| 65 | `python3 -B -m unittest discover -s tests -k Cookies -q` | `7 métodos · OK` | Pruebas de Cookies |
| 66 | `python3 -B -m unittest discover -s tests -k CSRF -q` | `8 métodos · OK` | Pruebas de CSRF |
| 67 | `python3 -B -m unittest discover -s tests -k Peticion -q` | `8 métodos · OK` | Pruebas de Peticion |
| 68 | `python3 -B -m unittest discover -s tests -k CORS -q` | `6 métodos · OK` | Pruebas de CORS |
| 69 | `python3 -B -m unittest discover -s tests -k Egress -q` | `9 métodos · OK` | Pruebas de Egress |
| 70 | `python3 -B -m unittest discover -s tests -k Salida -q` | `6 métodos · OK` | Pruebas de Salida |
| 71 | `python3 -B -m unittest discover -s tests -k Carga -q` | `9 métodos · OK` | Pruebas de Carga |
| 72 | `python3 -B -m unittest discover -s tests -k Almacen -q` | `6 métodos · OK` | Pruebas de Almacen |
| 73 | `python3 -B -m unittest discover -s tests -k ZIP -q` | `7 métodos · OK` | Pruebas de ZIP |
| 74 | `python3 -B -m unittest discover -s tests -k Cuarentena -q` | `6 métodos · OK` | Pruebas de Cuarentena |
| 75 | `python3 -B -m unittest discover -s tests -k Acceso -q` | `9 métodos · OK` | Pruebas de Acceso |
| 76 | `python3 -B -m unittest discover -s tests -k Propiedades -q` | `5 métodos · OK` | Pruebas de Propiedades |
| 77 | `python3 -B -m unittest discover -s tests -k Descarga -q` | `6 métodos · OK` | Pruebas de Descarga |
| 78 | `python3 -B -m unittest discover -s tests -k Cache -q` | `5 métodos · OK` | Pruebas de Cache |
| 79 | `python3 -B -m unittest discover -s tests -k Temporal -q` | `9 métodos · OK` | Pruebas de Temporal |
| 80 | `python3 -B -m unittest discover -s tests -k Mensajes -q` | `6 métodos · OK` | Pruebas de Mensajes |
| 81 | `python3 -B -m unittest discover -s tests -k Cabeceras -q` | `4 métodos · OK` | Pruebas de Cabeceras |
| 82 | `python3 -B -m unittest discover -s tests -k Limites -q` | `6 métodos · OK` | Pruebas de Limites |
| 83 | `python3 -B -m unittest discover -s tests -k RAG -q` | `5 métodos · OK` | Pruebas de RAG |
| 84 | `python3 -B -m unittest discover -s tests -k Auditoria -q` | `4 métodos · OK` | Pruebas de Auditoria |
| 85 | `python3 -B -m unittest discover -s tests -k Matrices -q` | `3 métodos · OK` | Pruebas de Matrices |
| 86 | `node --test frontend/dom.test.mjs` | `9 pruebas · OK` | 9 pruebas Node |

## Regresión dirigida

| N.º | Comando | Resultado observado | Finalidad |
|---:|---|---|---|
| 87 | `python3 -B -m unittest discover -s tests -k test_objetos -q` | `1 métodos · OK` | test_objetos |
| 88 | `python3 -B -m unittest discover -s tests -k test_csrf_contrato -q` | `1 métodos · OK` | test_csrf_contrato |
| 89 | `python3 -B -m unittest discover -s tests -k test_cors_matriz -q` | `1 métodos · OK` | test_cors_matriz |
| 90 | `python3 -B -m unittest discover -s tests -k test_atributo -q` | `1 métodos · OK` | test_atributo |
| 91 | `python3 -B -m unittest discover -s tests -k test_nonce_forma -q` | `1 métodos · OK` | test_nonce_forma |
| 92 | `python3 -B -m unittest discover -s tests -k test_otro -q` | `3 métodos · OK` | test_otro |
| 93 | `python3 -B -m unittest discover -s tests -k test_sesion_no_texto -q` | `1 métodos · OK` | test_sesion_no_texto |
| 94 | `python3 -B -m unittest discover -s tests -k test_revocacion -q` | `1 métodos · OK` | test_revocacion |
| 95 | `python3 -B -m unittest discover -s tests -k test_cross_site -q` | `1 métodos · OK` | test_cross_site |
| 96 | `python3 -B -m unittest discover -s tests -k test_fetch_ausente -q` | `1 métodos · OK` | test_fetch_ausente |
| 97 | `python3 -B -m unittest discover -s tests -k test_mixta -q` | `1 métodos · OK` | test_mixta |
| 98 | `python3 -B -m unittest discover -s tests -k test_respuesta_ajena -q` | `1 métodos · OK` | test_respuesta_ajena |
| 99 | `python3 -B -m unittest discover -s tests -k test_redirect -q` | `1 métodos · OK` | test_redirect |
| 100 | `python3 -B -m unittest discover -s tests -k test_exceso -q` | `1 métodos · OK` | test_exceso |
| 101 | `python3 -B -m unittest discover -s tests -k test_control -q` | `1 métodos · OK` | test_control |
| 102 | `python3 -B -m unittest discover -s tests -k test_privado -q` | `1 métodos · OK` | test_privado |
| 103 | `python3 -B -m unittest discover -s tests -k test_miembro_ajeno -q` | `1 métodos · OK` | test_miembro_ajeno |
| 104 | `python3 -B -m unittest discover -s tests -k test_recorte -q` | `1 métodos · OK` | test_recorte |
| 105 | `python3 -B -m unittest discover -s tests -k test_distinto -q` | `2 métodos · OK` | test_distinto |
| 106 | `python3 -B -m unittest discover -s tests -k test_acl -q` | `3 métodos · OK` | test_acl |
| 107 | `python3 -B -m unittest discover -s tests -k test_no_mutacion -q` | `1 métodos · OK` | test_no_mutacion |
| 108 | `python3 -B -m unittest discover -s tests -k test_copia -q` | `1 métodos · OK` | test_copia |
| 109 | `python3 -B -m unittest discover -s tests -k test_repetido -q` | `1 métodos · OK` | test_repetido |
| 110 | `python3 -B -m unittest discover -s tests -k test_expirado -q` | `1 métodos · OK` | test_expirado |
| 111 | `python3 -B -m unittest discover -s tests -k test_sin_fuente -q` | `1 métodos · OK` | test_sin_fuente |
| 112 | `python3 -B -m unittest discover -s tests -k test_intacto -q` | `1 métodos · OK` | test_intacto |
| 113 | `python3 -B -m unittest discover -s tests -k test_preflight -q` | `3 métodos · OK` | test_preflight |
| 114 | `python3 -B -m unittest discover -s tests -k test_gate -q` | `1 métodos · OK` | test_gate |

## Entorno, versiones y revisión

| N.º | Comando | Resultado observado | Finalidad |
|---:|---|---|---|
| 115 | `python3 --version` | `Python 3.12.16` | Versión Python |
| 116 | `node --version` | `v24.24.0` | Versión Node |
| 117 | `python3 -B -c 'import importlib.metadata as m; print(m.version('"'"'fastapi'"'"'))'` | `0.141.1` | FastAPI instalado |
| 118 | `python3 -B -c 'import importlib.metadata as m; print(m.version('"'"'starlette'"'"'))'` | `1.6.0` | Starlette instalada |
| 119 | `python3 -B -c 'import importlib.metadata as m; print(m.version('"'"'httpx'"'"'))'` | `0.28.1` | HTTPX instalado |
| 120 | `python3 -B -c 'import importlib.metadata as m; print(m.version('"'"'pydantic'"'"'))'` | `2.13.4` | Pydantic instalado, no modelo de entrada del taller |
| 121 | `python3 -B -c 'from pathlib import Path; import ast; p=list(Path('"'"'codigo'"'"').glob('"'"'*.py'"'"')); [ast.parse(x.read_text()) for x in p]; print(len(p))'` | `27` | Sintaxis de programas Python propios |
| 122 | `node --check frontend/dom.mjs` | `` | Sintaxis JS |
| 123 | `node --check frontend/dom.test.mjs` | `` | Sintaxis tests JS |
| 124 | `python3 -B -m unittest discover -s tests -q` | `178 métodos · OK` | Suite Python completa |
| 125 | `python3 -B -m json.tool fixtures/documentos.json` | `[ { "acl": [ "ana", "leo", "rev" ], "estado": "borrador", "id": 1, "tenant": "A", "titulo": "Contrato A" }, { "acl": [ "ana" ], "estado": "firmado", "id": 2, "tenant": "A", "titulo": "Reservado A" }, { … (extracto)` | Sintaxis snapshot, no autorización |
| 126 | `python3 -B -m json.tool fixtures/asgi.json` | `{ "B": { "estado": "borrador", "id": 1, "titulo": "Contrato B" }, "antes": { "estado": "borrador", "id": 1, "titulo": "Contrato A" }, "cors": true, "cors_ajeno": true, "descarga_attachment": true, "desp… (extracto)` | Sintaxis snapshot ASGI |
| 127 | `python3 -B -m json.tool fixtures/controles.json` | `{ "controles": { "almacen_produccion": "NO_EJECUTADO", "asgi": "PASA_LOCAL", "auth_sesion_real": "NO_EJECUTADO", "av_cdr_real": "NO_EJECUTADO", "bloques": "PASA_LOCAL", "cache": "PASA_LOCAL", "capacidad… (extracto)` | Sintaxis snapshot integrador |
| 128 | `python3 -B -c 'from pathlib import Path; print(len(list(Path('"'"'laboratorios'"'"').glob('"'"'*.md'"'"'))))'` | `28` | Inventario de laboratorios |

**Total: 128 comandos distintos con salida 0.** No son 128 controles independientes; se reutilizan modelos y fixtures.
