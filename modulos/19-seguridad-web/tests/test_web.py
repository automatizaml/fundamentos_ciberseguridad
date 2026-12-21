from pathlib import Path
import sys, unittest,io,hashlib,json,zipfile
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
import origen,html_seguro,enlaces,rico,csp,cookies,csrf,peticion,cors,egress,salida,carga,almacen,archivo_zip,cuarentena,acceso,propiedades,descarga,cache,enlace_temporal,mensajes,cabeceras,limites,rag,auditoria
class Origen(unittest.TestCase):
    def test_igual(self):self.assertTrue(origen.mismo("https://portal.lab.test","https://portal.lab.test"))
    def test_host(self):self.assertFalse(origen.mismo("https://portal.lab.test","https://api.lab.test"))
    def test_puerto(self):self.assertFalse(origen.mismo("https://portal.lab.test","https://portal.lab.test:8443"))
    def test_fuera(self):self.assertIsNone(origen.origen("https://otro.lab.test"))
    def test_ausente(self):self.assertFalse(origen.mismo(None,None))
class HTML(unittest.TestCase):
    def test_tags(self):self.assertEqual(html_seguro.ejemplo()["tags"],["p"])
    def test_texto(self):self.assertEqual(html_seguro.ejemplo()["texto"],'Informe <Q1> & "Marco"')
    def test_atributo(self):self.assertEqual(html_seguro.ejemplo()["atributos"],[("title",'Informe <Q1> & "Marco"')])
    def test_escape(self):self.assertIn("&lt;Q1&gt;",html_seguro.ejemplo()["html"])
    def test_tipo(self):
        with self.assertRaises(ValueError):html_seguro.render(3)
    def test_largo(self):
        with self.assertRaises(ValueError):html_seguro.render("a"*121)
class Enlaces(unittest.TestCase):
    def test_destino(self):self.assertEqual(enlaces.destino("inicio"),"/portal")
    def test_documentos(self):self.assertEqual(enlaces.destino("documentos"),"/portal/documentos")
    def test_extra(self):
        with self.assertRaises(ValueError):enlaces.destino("otro")
    def test_tipo(self):
        with self.assertRaises(ValueError):enlaces.destino([])
class Rico(unittest.TestCase):
    def test_texto(self):self.assertEqual(rico.ejemplo(),"<strong>Contrato A &amp; B</strong><p>&lt;anexo&gt;</p>")
    def test_tipo(self):
        with self.assertRaises(ValueError):rico.render([{"tipo":"otro","texto":"aula"}])
    def test_extra(self):
        with self.assertRaises(ValueError):rico.render([{"tipo":"parrafo","texto":"aula","atributo":"otro"}])
    def test_cantidad(self):
        with self.assertRaises(ValueError):rico.render([{"tipo":"parrafo","texto":"aula"}]*9)
    def test_vacio(self):
        with self.assertRaises(ValueError):rico.render([])
class CSP(unittest.TestCase):
    def test_nonce(self):
        n,p=csp.dinamica();self.assertTrue(csp.verificar(n,p))
    def test_otro(self):
        n,p=csp.dinamica();m,q=csp.dinamica();self.assertNotEqual(n,m);self.assertFalse(csp.verificar(n,q))
    def test_nonce_forma(self):
        n='!'*32;self.assertFalse(csp.verificar(n,csp.ESTATICA+"; script-src 'nonce-"+n+"'"))
    def test_marcos(self):self.assertIn("frame-ancestors 'none'",csp.estatica())
    def test_base_uri(self):self.assertIn("base-uri 'none'",csp.estatica())
    def test_sin_script(self):self.assertNotIn("unsafe-inline",csp.estatica())
class Cookies(unittest.TestCase):
    def test_base(self):self.assertEqual(cookies.revisar(cookies.BASE),[])
    def test_secure(self):self.assertIn("secure",cookies.revisar({**cookies.BASE,"secure":False}))
    def test_http_only(self):self.assertIn("http_only",cookies.revisar({**cookies.BASE,"http_only":False}))
    def test_same_site(self):self.assertIn("same_site",cookies.revisar({**cookies.BASE,"same_site":"None"}))
    def test_domain(self):self.assertIn("domain",cookies.revisar({**cookies.BASE,"domain":"lab.test"}))
    def test_path(self):self.assertIn("path",cookies.revisar({**cookies.BASE,"path":"/portal"}))
    def test_ttl(self):self.assertIn("max_age",cookies.revisar({**cookies.BASE,"max_age":901}))
class CSRF(unittest.TestCase):
    def setUp(self):
        self.v=csrf.Tokens();self.a=self.v.emitir("sesion-A");self.b=self.v.emitir("sesion-B")
    def test_propio(self):self.assertTrue(self.v.verificar("sesion-A",self.a))
    def test_otro(self):self.assertFalse(self.v.verificar("sesion-B",self.a))
    def test_sesion_no_texto(self):self.assertFalse(self.v.verificar([],self.a))
    def test_ausente(self):self.assertFalse(self.v.verificar("sesion-A",None))
    def test_noascii(self):self.assertFalse(self.v.verificar("sesion-A","ñ"*len(self.a)))
    def test_revocacion(self):
        self.v.revocar("sesion-A");self.assertFalse(self.v.verificar("sesion-A",self.a))
    def test_rotar(self):
        t=self.v.emitir("sesion-A");self.assertFalse(self.v.verificar("sesion-A",self.a));self.assertTrue(self.v.verificar("sesion-A",t))
    def test_sesion(self):
        with self.assertRaises(ValueError):self.v.emitir("otra")
class Peticion(unittest.TestCase):
    def test_base(self):self.assertTrue(peticion.autorizar("POST",peticion.ORIGEN,"same-origin","application/json",True))
    def test_get(self):self.assertFalse(peticion.autorizar("GET",peticion.ORIGEN,"same-origin","application/json",True))
    def test_origen(self):self.assertFalse(peticion.autorizar("POST","https://api.lab.test","same-site","application/json",True))
    def test_ausente(self):self.assertFalse(peticion.autorizar("POST",None,None,"application/json",True))
    def test_token(self):self.assertFalse(peticion.autorizar("POST",peticion.ORIGEN,"same-origin","application/json",False))
    def test_tipo(self):self.assertFalse(peticion.autorizar("POST",peticion.ORIGEN,"same-origin","text/plain",True))
    def test_cross_site(self):self.assertFalse(peticion.autorizar("POST",peticion.ORIGEN,"cross-site","application/json",True))
    def test_fetch_ausente(self):self.assertTrue(peticion.autorizar("POST",peticion.ORIGEN,None,"application/json",True))
class CORS(unittest.TestCase):
    def test_preflight(self):self.assertEqual(cors.preflight(cors.ORIGEN,"POST",("Content-Type",))["Access-Control-Allow-Origin"],cors.ORIGEN)
    def test_vary(self):self.assertIn("Origin",cors.preflight(cors.ORIGEN,"GET",())["Vary"])
    def test_credenciales(self):self.assertEqual(cors.preflight(cors.ORIGEN,"GET",())["Access-Control-Allow-Credentials"],"true")
    def test_origen(self):self.assertEqual(cors.preflight("https://otro.lab.test","GET",()),{})
    def test_metodo(self):self.assertEqual(cors.preflight(cors.ORIGEN,"DELETE",()),{})
    def test_header(self):self.assertEqual(cors.preflight(cors.ORIGEN,"POST",("X-Otro",)),{})
class Egress(unittest.TestCase):
    def test_valido(self):self.assertEqual(egress.plan("catalogo",("192.0.2.10",))["red"],"NO_CONECTAR_FIXTURE")
    def test_v6(self):self.assertIsNotNone(egress.plan("catalogo",("2001:db8::10",)))
    def test_ambas(self):self.assertIsNotNone(egress.plan("catalogo",("192.0.2.10","2001:db8::10")))
    def test_respuesta_ajena(self):self.assertIsNone(egress.plan("catalogo",("192.0.2.20",)))
    def test_mixta(self):self.assertIsNone(egress.plan("catalogo",("192.0.2.10","192.0.2.20")))
    def test_repetida(self):self.assertIsNone(egress.plan("catalogo",("192.0.2.10","192.0.2.10")))
    def test_sin_dns(self):self.assertIsNone(egress.plan("catalogo",()))
    def test_destino(self):self.assertIsNone(egress.plan("otro",("192.0.2.10",)))
    def test_tipo(self):self.assertIsNone(egress.plan("catalogo",(1,)))
class Salida(unittest.TestCase):
    def test_ok(self):self.assertTrue(salida.aceptar(200,"application/json",4096,1500,0))
    def test_redirect(self):self.assertFalse(salida.aceptar(302,"application/json",2,5,1))
    def test_tiempo(self):self.assertFalse(salida.aceptar(200,"application/json",10,1501,0))
    def test_bytes(self):self.assertFalse(salida.aceptar(200,"application/json",4097,0,0))
    def test_tipo(self):self.assertFalse(salida.aceptar(200,"text/plain",2,5,0))
    def test_salto(self):self.assertFalse(salida.aceptar(200,"application/json",2,5,1))
class Carga(unittest.TestCase):
    def test_texto(self):self.assertEqual(carga.ejemplo()["bytes"],17)
    def test_sha(self):self.assertEqual(carga.ejemplo()["sha256"],hashlib.sha256(b"Contrato de aula\n").hexdigest())
    def test_cuarentena(self):self.assertEqual(carga.ejemplo()["estado"],"CUARENTENA")
    def test_limite(self):self.assertEqual(carga.recibir(io.BytesIO(b"x"*4096),"text/plain")["bytes"],4096)
    def test_exceso(self):
        with self.assertRaises(ValueError):carga.recibir(io.BytesIO(b"x"*4097),"text/plain")
    def test_tipo(self):
        with self.assertRaises(ValueError):carga.recibir(io.BytesIO(b"x"),"application/pdf")
    def test_unicode(self):
        with self.assertRaises(ValueError):carga.recibir(io.BytesIO(b"\xff"),"text/plain")
    def test_control(self):
        with self.assertRaises(ValueError):carga.recibir(io.BytesIO(b"\x00"),"text/plain")
    def test_vacio(self):
        with self.assertRaises(ValueError):carga.recibir(io.BytesIO(b""),"text/plain")
class Almacen(unittest.TestCase):
    def test_privado(self):self.assertTrue(almacen.ejemplo()["privado"])
    def test_id(self):self.assertEqual(almacen.ejemplo()["longitud_id"],36)
    def test_digest(self):self.assertEqual(almacen.guardar(b"aula")["sha256"],hashlib.sha256(b"aula").hexdigest())
    def test_contenido(self):self.assertTrue(almacen.ejemplo()["coincide"])
    def test_base(self):self.assertTrue(almacen.ejemplo()["en_base"])
    def test_vacio(self):
        with self.assertRaises(ValueError):almacen.guardar(b"")
class ZIP(unittest.TestCase):
    def test_repetible(self):self.assertTrue(archivo_zip.ejemplo()["determinista"])
    def test_miembros(self):self.assertEqual(archivo_zip.ejemplo()["miembros"],["documento.txt","indice.txt"])
    def test_invalidos(self):self.assertIsNone(archivo_zip.inspeccionar(b"no zip"))
    def test_nombre(self):
        with self.assertRaises(ValueError):archivo_zip.construir({"otro.txt":b"x"})
    def test_mayor(self):
        with self.assertRaises(ValueError):archivo_zip.construir({"documento.txt":b"x"*1025})
    def test_recorte(self):
        self.assertIsNone(archivo_zip.inspeccionar(archivo_zip.construir({"documento.txt":b"aula"})[:-10]))
    def test_miembro_ajeno(self):
        b=io.BytesIO()
        with zipfile.ZipFile(b,"w") as z:z.writestr("otro.txt",b"aula")
        self.assertIsNone(archivo_zip.inspeccionar(b.getvalue()))
class Cuarentena(unittest.TestCase):
    def setUp(self):
        self.b=b"aula";self.r=cuarentena.Revision(hashlib.sha256(self.b).hexdigest(),"scanner-fixture-v1","LIMPIO_MODELO")
    def test_apto(self):self.assertEqual(cuarentena.evaluar(self.b,self.r,True),"APTO_MODELO")
    def test_distinto(self):self.assertEqual(cuarentena.evaluar(b"otro",self.r,True),"ARTEFACTO_DISTINTO")
    def test_sin_revision(self):self.assertEqual(cuarentena.evaluar(self.b,None,True),"PENDIENTE")
    def test_denegado(self):self.assertEqual(cuarentena.evaluar(self.b,self.r,False),"DENEGADO")
    def test_scanner(self):self.assertEqual(cuarentena.evaluar(self.b,cuarentena.Revision(self.r.digest,"otro","LIMPIO_MODELO"),True),"CUARENTENA")
    def test_no_limpio(self):self.assertEqual(cuarentena.evaluar(self.b,cuarentena.Revision(self.r.digest,self.r.scanner,"PENDIENTE"),True),"CUARENTENA")
class Acceso(unittest.TestCase):
    def test_propio(self):self.assertEqual(acceso.obtener("ana","A",1,"leer").titulo,"Contrato A")
    def test_ajeno(self):self.assertIsNone(acceso.obtener("ana","B",1,"leer"))
    def test_acl(self):self.assertIsNone(acceso.obtener("leo","A",2,"leer"))
    def test_lector(self):self.assertIsNone(acceso.obtener("leo","A",1,"editar"))
    def test_firmado(self):self.assertIsNone(acceso.obtener("ana","A",2,"editar"))
    def test_revocado(self):self.assertIsNone(acceso.obtener("rev","A",1,"leer"))
    def test_ausente(self):self.assertIsNone(acceso.obtener("ana","A",3,"leer"))
    def test_dto(self):self.assertEqual(set(acceso.dto(acceso.obtener("ana","A",1,"leer"))),{"id","titulo","estado"})
    def test_tipo(self):self.assertIsNone(acceso.obtener("ana","A",True,"leer"))
class Propiedades(unittest.TestCase):
    def test_valido(self):self.assertEqual(propiedades.editar("ana","A",1,{"titulo":"Nuevo"})["titulo"],"Nuevo")
    def test_ajeno(self):self.assertIsNone(propiedades.editar("ana","B",1,{"titulo":"Nuevo"}))
    def test_estado(self):
        with self.assertRaises(ValueError):propiedades.editar("ana","A",1,{"titulo":"Nuevo","estado":"firmado"})
    def test_extra(self):
        with self.assertRaises(ValueError):propiedades.editar("ana","A",1,{"titulo":"Nuevo","tenant":"B"})
    def test_no_mutacion(self):
        propiedades.editar("ana","A",1,{"titulo":"Nuevo"});self.assertEqual(acceso.obtener("ana","A",1,"leer").titulo,"Contrato A")
class Descarga(unittest.TestCase):
    def test_status(self):self.assertEqual(descarga.entregar("ana","A",1)[0],200)
    def test_cache(self):self.assertEqual(descarga.entregar("ana","A",1)[1]["Cache-Control"],"private, no-store")
    def test_tipo(self):self.assertEqual(descarga.entregar("ana","A",1)[1]["Content-Type"],"application/octet-stream")
    def test_attachment(self):self.assertEqual(descarga.entregar("ana","A",1)[1]["Content-Disposition"],'attachment; filename="documento-1.bin"')
    def test_ajeno(self):self.assertEqual(descarga.entregar("ana","B",1),(404,{"Cache-Control":"no-store"},b""))
    def test_acl(self):self.assertEqual(descarga.entregar("leo","A",2)[0],404)
class Cache(unittest.TestCase):
    def test_a_b(self):self.assertNotEqual(cache.ejemplo()["a"],cache.ejemplo()["b"])
    def test_ajeno(self):self.assertIsNone(cache.ejemplo()["otro"])
    def test_invalida(self):self.assertEqual(cache.ejemplo()["restantes"],1)
    def test_copia(self):
        c=cache.Cache();a=c.leer("ana","A",1,1);a["titulo"]="otro";self.assertEqual(c.leer("ana","A",1,1)["titulo"],"Contrato A")
    def test_revision(self):
        c=cache.Cache();c.leer("ana","A",1,1);c.leer("ana","A",1,2);self.assertEqual(c.cantidad(),2)
class Temporal(unittest.TestCase):
    def setUp(self):
        self.c=enlace_temporal.Capacidades();self.p,self.f=self.c.emitir("ana","A",1,100)
    def test_propio(self):self.assertTrue(self.c.consumir(self.p,self.f,"ana",101))
    def test_otro(self):self.assertFalse(self.c.consumir(self.p,self.f,"bea",101))
    def test_repetido(self):
        self.assertTrue(self.c.consumir(self.p,self.f,"ana",101));self.assertFalse(self.c.consumir(self.p,self.f,"ana",102))
    def test_expirado(self):self.assertFalse(self.c.consumir(self.p,self.f,"ana",130))
    def test_antes(self):self.assertFalse(self.c.consumir(self.p,self.f,"ana",99))
    def test_distinto(self):self.assertFalse(self.c.consumir({**self.p,"id":2},self.f,"ana",101))
    def test_nonce_largo(self):self.assertFalse(self.c.consumir({**self.p,'nonce':'a'*33},self.f,'ana',101))
    def test_exp_distinto(self):self.assertFalse(self.c.consumir({**self.p,'exp':131},self.f,'ana',101))
    def test_denegada(self):
        with self.assertRaises(ValueError):self.c.emitir("ana","B",1,100)
class Mensajes(unittest.TestCase):
    def setUp(self):self.f=object();self.m={"tipo":"visor-listo","id":1}
    def test_valido(self):self.assertEqual(mensajes.recibir(mensajes.ORIGEN,self.f,self.f,self.m),self.m)
    def test_origen(self):self.assertIsNone(mensajes.recibir("https://otro.lab.test",self.f,self.f,self.m))
    def test_sin_fuente(self):self.assertIsNone(mensajes.recibir(mensajes.ORIGEN,None,None,self.m))
    def test_fuente(self):self.assertIsNone(mensajes.recibir(mensajes.ORIGEN,object(),self.f,self.m))
    def test_extra(self):self.assertIsNone(mensajes.recibir(mensajes.ORIGEN,self.f,self.f,{**self.m,"dato":"extra"}))
    def test_tipo(self):self.assertIsNone(mensajes.recibir(mensajes.ORIGEN,self.f,self.f,{"tipo":"visor-listo","id":True}))
class Cabeceras(unittest.TestCase):
    def test_base(self):self.assertEqual(cabeceras.revisar(cabeceras.BASE),[])
    def test_csp(self):self.assertEqual(cabeceras.ejemplo()["sin_csp"],["Content-Security-Policy"])
    def test_frame(self):self.assertIn("X-Frame-Options",cabeceras.revisar({**cabeceras.BASE,"X-Frame-Options":"SAMEORIGIN"}))
    def test_cache(self):self.assertIn("Cache-Control",cabeceras.revisar({**cabeceras.BASE,"Cache-Control":"public"}))
class Limites(unittest.TestCase):
    def test_borde(self):self.assertTrue(limites.admitir(4096,3,1500,10))
    def test_bytes(self):self.assertFalse(limites.admitir(4097,3,1500,10))
    def test_archivos(self):self.assertFalse(limites.admitir(4096,4,1500,10))
    def test_ms(self):self.assertFalse(limites.admitir(4096,3,1501,10))
    def test_solicitudes(self):self.assertFalse(limites.admitir(4096,3,1500,11))
    def test_bool(self):self.assertFalse(limites.admitir(True,3,1500,10))
class RAG(unittest.TestCase):
    def test_propio(self):self.assertEqual(rag.herramienta("ana","A",{"accion":"resumen","id":1})["titulo"],"Contrato A")
    def test_ajeno(self):self.assertIsNone(rag.herramienta("ana","B",{"accion":"resumen","id":1}))
    def test_acl(self):self.assertIsNone(rag.herramienta("leo","A",{"accion":"resumen","id":2}))
    def test_accion(self):self.assertIsNone(rag.herramienta("ana","A",{"accion":"otra","id":1}))
    def test_parametros(self):self.assertIsNone(rag.herramienta("ana","A",{"accion":"resumen","id":1,"tenant":"B"}))
class Auditoria(unittest.TestCase):
    def test_claves(self):self.assertEqual(set(json.loads(auditoria.ejemplo())),{"actor","tenant","accion","resultado","correlacion"})
    def test_actor(self):
        with self.assertRaises(ValueError):auditoria.evento("otro","leer","PASA",1)
    def test_resultado(self):
        with self.assertRaises(ValueError):auditoria.evento("ana","leer","otro",1)
    def test_correlacion(self):
        with self.assertRaises(ValueError):auditoria.evento("ana","leer","PASA",True)
class Matrices(unittest.TestCase):
    def test_objetos(self):
        # 4 actores, 4 objetos, 2 acciones = 32 criterios independientes.
        lecturas={"ana":{("A",1),("A",2)},"bea":{("B",1),("B",3)},"leo":{("A",1)},"rev":set()}
        escrituras={"ana":{("A",1)},"bea":{("B",1),("B",3)},"leo":set(),"rev":set()}
        for s in lecturas:
            for t,i in acceso.DOCS:
                for accion,esperado in (("leer",lecturas),("editar",escrituras)):
                    with self.subTest(s=s,t=t,i=i,accion=accion):
                        self.assertEqual(acceso.obtener(s,t,i,accion) is not None,(t,i) in esperado[s])
    def test_csrf_contrato(self):
        for metodo in ("GET","POST"):
            for o in (None,peticion.ORIGEN,"https://otro.lab.test"):
                for token in (True,False):
                    for fetch in ("same-origin","cross-site",None):
                        with self.subTest(m=metodo,o=o,token=token,fetch=fetch):
                            self.assertEqual(peticion.autorizar(metodo,o,fetch,"application/json",token),
                                metodo=="POST" and o==peticion.ORIGEN and token and fetch!="cross-site")
    def test_cors_matriz(self):
        for o in (cors.ORIGEN,"https://otro.lab.test",None):
            for metodo in ("GET","POST","DELETE"):
                for hs in ((),("Content-Type",),("X-Otro",)):
                    with self.subTest(o=o,m=metodo,h=hs):
                        self.assertEqual(bool(cors.preflight(o,metodo,hs)),o==cors.ORIGEN and metodo!="DELETE" and hs!=("X-Otro",))
