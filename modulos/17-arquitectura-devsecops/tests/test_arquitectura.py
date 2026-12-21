import sys,unittest,io,zipfile,json
from pathlib import Path
from dataclasses import replace
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
import dfd as d, datos as da, stride as st, riesgo as ri, trazabilidad as tr
import origen as o, proxy as p, proyeccion as pr, contexto as ct, segmentos as sg
import http_local as h, config as cfg, sast as sa, sca as sc, sbom as sb
import artefacto as ar, procedencia as po, cicd as ci, gate as g, despliegue as de, integrador as it

class DFD(unittest.TestCase):
    def test_valido(self):self.assertEqual(d.validar(d.NODOS,d.FLUJOS),[])
    def test_cruces(self):self.assertEqual(d.cruces(d.NODOS,d.FLUJOS),("F01","F02","F04","F05","F06","F07","F08","F09","F10"))
    def test_nodo_duplicado(self):self.assertIn("nodo duplicado",d.validar(d.NODOS+(d.NODOS[0],),d.FLUJOS))
    def test_flujo_duplicado(self):self.assertIn("flujo duplicado",d.validar(d.NODOS,d.FLUJOS+(d.FLUJOS[0],)))
    def test_destino_ausente(self):self.assertIn("flujo:F01",d.validar(d.NODOS,(replace(d.FLUJOS[0],destino="otro"),)))
    def test_self_loop(self):self.assertIn("flujo:F01",d.validar(d.NODOS,(replace(d.FLUJOS[0],destino="browser"),)))
    def test_zona_vacia(self):self.assertIn("nodo:browser",d.validar((replace(d.NODOS[0],zona=""),)+d.NODOS[1:],d.FLUJOS))
    def test_cruce_invalido(self):
        with self.assertRaises(ValueError):d.cruces(d.NODOS, (replace(d.FLUJOS[0],destino="otro"),))

class Datos(unittest.TestCase):
    def test_vista(self):self.assertEqual(da.seleccionar(da.CAMPOS,"vista","confidencial","A","A"),("id","estado","titulo"))
    def test_auditoria(self):self.assertEqual(da.seleccionar(da.CAMPOS,"auditoria","interno","A","A"),("id","estado"))
    def test_otro_tenant(self):self.assertEqual(da.seleccionar(da.CAMPOS,"vista","restringido","A","B"),())
    def test_techo(self):self.assertEqual(da.seleccionar(da.CAMPOS,"vista","interno","A","A"),("id","estado"))
    def test_no_finalidad(self):self.assertEqual(da.seleccionar(da.CAMPOS,"otro","restringido","A","A"),())
    def test_clase_invalida(self):self.assertFalse(da.autorizar(replace(da.CAMPOS[0],clase="otro"),"vista","restringido","A","A"))
    def test_ambito_vacio(self):self.assertEqual(da.seleccionar(da.CAMPOS,"vista","restringido","",""),())
    def test_operacion(self):self.assertEqual(da.seleccionar(da.CAMPOS,"operacion","restringido","A","A"),("referencia_clave",))

class STRIDE(unittest.TestCase):
    def test_valido(self):self.assertEqual(st.revisar(st.AMENAZAS),[])
    def test_resumen(self):self.assertEqual(st.resumen(st.AMENAZAS),{"S":1,"T":2,"R":2,"I":2,"D":1,"E":2})
    def test_categoria(self):self.assertEqual(st.revisar([replace(st.AMENAZAS[0],categoria="X")]),["T01"])
    def test_objetivo(self):self.assertEqual(st.revisar([replace(st.AMENAZAS[0],objetivo="otro")]),["T01"])
    def test_duplicado(self):self.assertEqual(st.revisar([st.AMENAZAS[0]]*2),["T01"])
    def test_requisito(self):self.assertEqual(st.revisar([replace(st.AMENAZAS[0],requisito="")]),["T01"])

class Riesgo(unittest.TestCase):
    def test_matriz(self):
        esperado=(("BAJO","BAJO","MEDIO"),("BAJO","MEDIO","ALTO"),("MEDIO","ALTO","CRITICO"))
        for i in range(1,4):
            for j in range(1,4):
                with self.subTest(i=i,j=j):self.assertEqual(ri.nivel(ri.Valor(i,j)),esperado[i-1][j-1])
    def test_incierto(self):self.assertEqual(ri.nivel(ri.Valor(None,2)),"INCIERTO")
    def test_bool(self):
        with self.assertRaises(ValueError):ri.nivel(ri.Valor(True,1))
    def test_fuera(self):
        with self.assertRaises(ValueError):ri.nivel(ri.Valor(4,2))
    def test_no_credito(self):self.assertEqual(ri.residual(ri.Valor(3,3),ri.Valor(3,1),"BLOQUEADO")["residual"],"NO_VERIFICADO")
    def test_hipotesis(self):self.assertEqual(ri.residual(ri.Valor(3,3),ri.Valor(3,1),"PASA")["residual"],"MEDIO")

class Trazabilidad(unittest.TestCase):
    def test_denominador(self):self.assertEqual(tr.ejemplo(),{"requisitos":10,"con_prueba":10,"pasa":1})
    def test_no_mapa(self):self.assertIn(("R01",None,"SIN_PRUEBA"),tr.medir(st.AMENAZAS,{}, {})["filas"])
    def test_no_ejecutado(self):self.assertIn(("R01","P01","NO_EJECUTADO"),tr.medir(st.AMENAZAS,tr.MAPA,{})["filas"])
    def test_otro_req(self):
        with self.assertRaises(ValueError):tr.medir(st.AMENAZAS,{"OTRO":"P01"},{})
    def test_otro_caso(self):
        with self.assertRaises(ValueError):tr.medir(st.AMENAZAS,tr.MAPA,{"P99":"PASA"})
    def test_estado(self):
        with self.assertRaises(ValueError):tr.medir(st.AMENAZAS,tr.MAPA,{"P01":"OK"})

class Origen(unittest.TestCase):
    def test_por_defecto(self):self.assertEqual(o.origen("https://app.lab.test"),("https","app.lab.test",443))
    def test_equivalencia(self):self.assertEqual(o.origen("https://app.lab.test:443"),o.origen("https://APP.lab.test"))
    def test_esquema(self):self.assertNotEqual(o.origen("http://app.lab.test"),o.origen("https://app.lab.test"))
    def test_puerto(self):self.assertNotEqual(o.origen("https://app.lab.test:444"),o.origen("https://app.lab.test"))
    def test_path(self):
        with self.assertRaises(ValueError):o.origen("https://app.lab.test/portal")
    def test_fuera_lab(self):
        with self.assertRaises(ValueError):o.origen("https://example.com")
    def test_usuario(self):
        with self.assertRaises(ValueError):o.origen("https://nombre@app.lab.test")
    def test_espacio(self):
        with self.assertRaises(ValueError):o.origen(" https://app.lab.test")
    def test_query(self):
        with self.assertRaises(ValueError):o.origen("https://app.lab.test?")
    def test_null(self):self.assertIsNone(o.cors("null","GET"))
    def test_origen_otro(self):self.assertIsNone(o.cors("https://otro.lab.test","GET"))
    def test_metodo(self):self.assertIsNone(o.cors("https://app.lab.test","PUT"))
    def test_header(self):self.assertIsNone(o.cors("https://app.lab.test","POST",("otra",)))
    def test_permitido(self):self.assertEqual(o.cors("https://app.lab.test","GET"),{"Access-Control-Allow-Origin":"https://app.lab.test","Vary":"Origin"})
    def test_credenciales(self):self.assertEqual(o.cors("https://app.lab.test","POST",("Content-Type",),True)["Access-Control-Allow-Credentials"],"true")
    def test_puerto_cero(self):
        with self.assertRaises(ValueError):o.origen("https://app.lab.test:0")

class Proxy(unittest.TestCase):
    def test_url(self):self.assertEqual(p.url_publica(p.EDGE,"/inicio"),"https://app.lab.test/portal/inicio")
    def test_directo(self):self.assertIsNone(p.contexto(replace(p.EDGE,peer="directo")))
    def test_host(self):self.assertIsNone(p.contexto(replace(p.EDGE,host="otro.lab.test")))
    def test_scheme(self):self.assertIsNone(p.contexto(replace(p.EDGE,scheme="http")))
    def test_prefijo(self):self.assertIsNone(p.contexto(replace(p.EDGE,prefijo="/otro")))
    def test_ruta_ajena(self):self.assertIsNone(p.url_publica(p.EDGE,"/otra"))

class Proyeccion(unittest.TestCase):
    def test_publico(self):self.assertEqual(pr.proyectar(pr.REGISTRO,"publico"),{"id":"D-1","estado":"aprobado"})
    def test_vista(self):self.assertEqual(set(pr.proyectar(pr.REGISTRO,"vista")),{"id","estado","titulo"})
    def test_extra(self):self.assertEqual(pr.proyectar({**pr.REGISTRO,"nuevo":"ficticio"},"publico"),pr.proyectar(pr.REGISTRO,"publico"))
    def test_perfil(self):self.assertIsNone(pr.proyectar(pr.REGISTRO,"otro"))
    def test_ausente(self):
        with self.assertRaises(ValueError):pr.proyectar({"id":"D-1"},"publico")
    def test_tipo(self):
        with self.assertRaises(ValueError):pr.proyectar({**pr.REGISTRO,"id":1},"publico")

class Contexto(unittest.TestCase):
    def setUp(self):self.t=ct.crear("AUTOR-A","A","D-1","resumir")
    def test_valido(self):self.assertTrue(ct.verificar(self.t))
    def test_otro_tenant(self):self.assertIsNone(ct.crear("AUTOR-A","B","D-1","resumir"))
    def test_ausente(self):self.assertIsNone(ct.crear("AUTOR-A","A","D-2","resumir"))
    def test_b(self):self.assertTrue(ct.verificar(ct.crear("AUTOR-B","B","D-2","resumir")))
    def test_revocado(self):self.assertIsNone(ct.crear("BAJA-A","A","D-1","resumir"))
    def test_verificar_revocacion(self):
        ids={**ct.IDENTIDADES,"AUTOR-A":replace(ct.IDENTIDADES["AUTOR-A"],activo=False)}
        self.assertFalse(ct.verificar(self.t,ids))
    def test_accion(self):self.assertIsNone(ct.crear("AUTOR-A","A","D-1","otra"))
    def test_cambio(self):self.assertFalse(ct.verificar(replace(self.t,tenant="B")))
    def test_sin_identidad(self):self.assertIsNone(ct.crear("OTRO","A","D-1","resumir"))

class Segmentos(unittest.TestCase):
    def test_arista(self):self.assertTrue(sg.permitido("web","api","https"))
    def test_no_directa(self):self.assertFalse(sg.permitido("browser","db","sql-tls"))
    def test_reversa(self):self.assertFalse(sg.permitido("api","web","https"))
    def test_canal(self):self.assertFalse(sg.permitido("web","api","http"))
    def test_igual(self):self.assertEqual(sg.auditar(sg.REGLAS),{"faltantes":[],"sobrantes":[]})
    def test_faltante(self):self.assertEqual(sg.auditar(sg.REGLAS-{("web","api","https")})["faltantes"],[("web","api","https")])
    def test_sobrante(self):self.assertEqual(sg.auditar(sg.REGLAS|{("browser","db","sql-tls")})["sobrantes"],[("browser","db","sql-tls")])

class HTTP(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.r=h.ejecutar()
    def test_rutas(self):self.assertEqual([x["ruta"] for x in self.r],["/salud","/resumen","/ausente"])
    def test_status(self):self.assertEqual([x["status"] for x in self.r],[200,200,404])
    def test_proyeccion(self):self.assertEqual(self.r[1]["datos"],{"id":"D-1","estado":"aprobado"})
    def test_error(self):self.assertEqual(self.r[2]["datos"],{"error":"no disponible"})
    def test_cache(self):self.assertTrue(all(x["cache"]=="no-store" for x in self.r))
    def test_nosniff(self):self.assertTrue(all(x["nosniff"]=="nosniff" for x in self.r))
    def test_tipo(self):self.assertTrue(all(x["tipo"]=="application/json" for x in self.r))
    def test_csp(self):self.assertTrue(all("frame-ancestors 'none'" in x["csp"] for x in self.r))
    def test_longitud(self):self.assertTrue(all(x["longitud_ok"] for x in self.r))
    def test_sin_hsts_http(self):self.assertFalse(any(x["hsts"] for x in self.r))

class Config(unittest.TestCase):
    def test_base(self):self.assertEqual(cfg.revisar(cfg.BASE),[])
    def test_esquema(self):self.assertEqual(cfg.revisar({**cfg.BASE,"extra":1}),["esquema"])
    def test_uid(self):self.assertEqual(cfg.revisar({**cfg.BASE,"uid":0}),["uid"])
    def test_imagen(self):self.assertEqual(cfg.revisar({**cfg.BASE,"imagen":"lab-app:latest"}),["imagen"])
    def test_rootfs(self):self.assertEqual(cfg.revisar({**cfg.BASE,"rootfs_lectura":False}),["rootfs"])
    def test_privilegios(self):self.assertEqual(cfg.revisar({**cfg.BASE,"privilegiado":True}),["privilegios"])
    def test_cap(self):self.assertEqual(cfg.revisar({**cfg.BASE,"cap_drop":[]}),["capabilities"])
    def test_puerto(self):self.assertEqual(cfg.revisar({**cfg.BASE,"publicaciones":[8080]}),["publicacion"])
    def test_red(self):self.assertEqual(cfg.revisar({**cfg.BASE,"redes":["datos"]}),["redes"])
    def test_ref(self):self.assertEqual(cfg.revisar({**cfg.BASE,"secretos_ref":[]}),["referencias"])
    def test_salud(self):self.assertEqual(cfg.revisar({**cfg.BASE,"healthcheck":False}),["salud"])

class SAST(unittest.TestCase):
    def test_valido(self):self.assertEqual(sa.analizar(sa.FUENTE),[])
    def test_llamada(self):self.assertEqual(sa.analizar("breakpoint()"),[{"regla":"LLAMADA","linea":1}])
    def test_import(self):self.assertEqual(sa.analizar("import socket"),[{"regla":"IMPORT","linea":1}])
    def test_from(self):self.assertEqual(sa.analizar("from subprocess import PIPE"),[{"regla":"IMPORT","linea":1}])
    def test_texto(self):self.assertEqual(sa.analizar("x='breakpoint()'"),[])
    def test_sintaxis(self):self.assertEqual(sa.analizar("def foo("),[{"regla":"SINTAXIS","linea":0}])
    def test_limite(self):
        with self.assertRaises(ValueError):sa.analizar(" "*4097)
    def test_linea(self):self.assertEqual(sa.analizar("\nx=1\nbreakpoint()"),[{"regla":"LLAMADA","linea":3}])

class SCA(unittest.TestCase):
    def test_valido(self):self.assertEqual(sc.validar(sc.LOCK),[])
    def test_fixture(self):self.assertEqual(sc.comparar(sc.LOCK,sc.AVISOS,True)["estado"],"SIN_COINCIDENCIAS_EN_FIXTURE")
    def test_avisos(self):
        lock={**sc.LOCK,"lab-util":{**sc.LOCK["lab-util"],"version":"1.1.0"}}
        self.assertEqual(sc.comparar(lock,sc.AVISOS,True)["hallazgos"],["LAB-001"])
    def test_sin_datos(self):self.assertEqual(sc.comparar(sc.LOCK,sc.AVISOS,False)["estado"],"SIN_DATOS_VIGENTES")
    def test_version(self):
        self.assertEqual(sc.comparar({**sc.LOCK,"lab-util":{**sc.LOCK["lab-util"],"version":"~1.2"}},sc.AVISOS,True)["estado"],"LOCK_INVALIDO")
    def test_hash(self):self.assertEqual(sc.validar({**sc.LOCK,"lab-util":{**sc.LOCK["lab-util"],"sha256":"a"}}),["lab-util"])
    def test_nombre(self):self.assertEqual(sc.validar({"otro":sc.LOCK["lab-util"]}),["otro"])

class SBOM(unittest.TestCase):
    def setUp(self):self.b=sb.construir(sc.LOCK,sb.GRAFO)
    def test_componentes(self):self.assertEqual([c["nombre"] for c in self.b["componentes"]],["lab-parser","lab-util"])
    def test_igual(self):self.assertTrue(sb.conciliar(self.b,sc.LOCK,sb.GRAFO))
    def test_ausente(self):self.assertFalse(sb.conciliar({**self.b,"componentes":self.b["componentes"][:1]},sc.LOCK,sb.GRAFO))
    def test_nodo(self):
        with self.assertRaises(ValueError):sb.construir(sc.LOCK,{"app":("lab-util",),"lab-util":()})
    def test_arista(self):
        with self.assertRaises(ValueError):sb.construir(sc.LOCK,{**sb.GRAFO,"app":("otro",)})
    def test_desconectado(self):
        with self.assertRaises(ValueError):sb.construir(sc.LOCK,{**sb.GRAFO,"lab-util":()})
    def test_duplicado(self):
        with self.assertRaises(ValueError):sb.construir(sc.LOCK,{**sb.GRAFO,"app":("lab-util","lab-util")})

class Artefacto(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.f=ar.fuentes();cls.z=ar.construir_zip(cls.f)
    def test_reproducible(self):self.assertEqual(self.z,ar.construir_zip(self.f))
    def test_orden(self):self.assertEqual(self.z,ar.construir_zip(dict(reversed(list(self.f.items())))))
    def test_hash(self):self.assertEqual(len(ar.sha(self.z)),64)
    def test_integridad(self):self.assertTrue(ar.comprobar(self.z,ar.manifiesto(self.f)))
    def test_archivo_diferente(self):self.assertFalse(ar.comprobar(self.z,ar.manifiesto({**self.f,"README.txt":b"otro"})))
    def test_blob_invalido(self):self.assertFalse(ar.comprobar(b"no zip",ar.manifiesto(self.f)))
    def test_fuente_ajena(self):
        with self.assertRaises(ValueError):ar.construir_zip({**self.f,"otro.txt":b"x"})
    def test_limite(self):
        with self.assertRaises(ValueError):ar.construir_zip({**self.f,"README.txt":b"x"*8193})
    def test_zip_no_esperado(self):
        b=io.BytesIO()
        with zipfile.ZipFile(b,"w") as z:z.writestr("otro.txt",b"x")
        self.assertFalse(ar.comprobar(b.getvalue(),ar.manifiesto(self.f)))
    def test_metadato(self):
        with zipfile.ZipFile(io.BytesIO(self.z)) as z:self.assertTrue(all(i.date_time==(2000,1,1,0,0,0) for i in z.infolist()))

class Procedencia(unittest.TestCase):
    def setUp(self):self.f=ar.fuentes();self.z=ar.construir_zip(self.f);self.p=po.declarar(self.f,self.z)
    def test_ok(self):self.assertTrue(po.verificar(self.p,self.f,self.z))
    def test_builder(self):self.assertFalse(po.verificar({**self.p,"builder":"otro"},self.f,self.z))
    def test_subject(self):self.assertFalse(po.verificar({**self.p,"subject":"0"*64},self.f,self.z))
    def test_fuente(self):self.assertFalse(po.verificar(self.p,{**self.f,"README.txt":b"otro"},self.z))
    def test_redeclarar(self):
        z=ar.construir_zip({**self.f,"README.txt":b"otro"})
        self.assertFalse(po.verificar(po.declarar(self.f,z),self.f,z))
    def test_no_autenticada(self):self.assertFalse(po.ejemplo()["autenticada"])

class CICD(unittest.TestCase):
    def test_base(self):self.assertEqual(ci.revisar(ci.PLAN),[])
    def test_jobs(self):self.assertEqual(ci.revisar({}),["jobs"])
    def test_dependencia(self):self.assertEqual(ci.revisar({**ci.PLAN,"gate":{**ci.PLAN["gate"],"deps":["verify"]}}),["gate:dependencias"])
    def test_confianza(self):self.assertEqual(ci.revisar({**ci.PLAN,"build":{**ci.PLAN["build"],"confianza":"externa"}}),["build:confianza"])
    def test_permisos(self):self.assertEqual(ci.revisar({**ci.PLAN,"verify":{**ci.PLAN["verify"],"permisos":["contents:write"]}}),["verify:permisos"])
    def test_tag(self):self.assertEqual(ci.revisar({**ci.PLAN,"build":{**ci.PLAN["build"],"acciones":["fixture/accion@v1"]}}),["build:pin"])
    def test_pin_forma(self):self.assertEqual(ci.revisar({**ci.PLAN,"build":{**ci.PLAN["build"],"acciones":["fixture/accion@"+"a"*40]}}),[])

class Gate(unittest.TestCase):
    def setUp(self):self.r="a"*64;self.a="b"*64;self.e=[g.Evidencia(k,self.r,self.a,"PASA") for k in sorted(g.CHECKS)]
    def go(self,e=None,r=None,a=None,aprobado=False):
        return g.evaluar(self.e if e is None else e,self.r,self.a,self.r if r is None else r,self.a if a is None else a,aprobado)
    def test_revision(self):self.assertEqual(self.go(),"REVISION_HUMANA")
    def test_candidato(self):self.assertEqual(self.go(aprobado=True),"CANDIDATO_SIMBOLICO")
    def test_artefacto(self):self.assertEqual(self.go(a="c"*64),"ARTEFACTO_DISTINTO")
    def test_identidad(self):self.assertEqual(self.go(a="c"),"IDENTIDAD_INVALIDA")
    def test_ausente(self):self.assertEqual(self.go(e=self.e[:-1]),"COBERTURA_INCOMPLETA")
    def test_duplicado(self):self.assertEqual(self.go(e=self.e+[self.e[0]]),"COBERTURA_INCOMPLETA")
    def test_evidencia_distinta(self):self.assertEqual(self.go(e=[replace(self.e[0],artefacto="c"*64)]+self.e[1:]),"EVIDENCIA_DISTINTA")
    def test_falla(self):self.assertEqual(self.go(e=[replace(self.e[0],resultado="FALLA")]+self.e[1:]),"DETENER")
    def test_bloqueado(self):self.assertEqual(self.go(e=[replace(self.e[0],resultado="BLOQUEADO")]+self.e[1:],aprobado=True),"PENDIENTE")

class Despliegue(unittest.TestCase):
    def test_sano(self):self.assertEqual(de.decidir(de.Ventana(200,1,150,True),True,True),"CANDIDATO_CONTINUAR")
    def test_muestra(self):self.assertEqual(de.decidir(de.Ventana(99,0,100,True),True,True),"MUESTRA_INSUFICIENTE")
    def test_error_frontera(self):self.assertEqual(de.decidir(de.Ventana(100,1,250,True),True,True),"CANDIDATO_CONTINUAR")
    def test_error(self):self.assertEqual(de.decidir(de.Ventana(100,2,250,True),True,True),"REVISAR_REVERSIÓN")
    def test_latencia(self):self.assertEqual(de.decidir(de.Ventana(100,0,251,True),True,True),"REVISAR_REVERSIÓN")
    def test_aislamiento(self):self.assertEqual(de.decidir(de.Ventana(1,0,1,False),False,False),"DETENER")
    def test_compatibilidad(self):self.assertEqual(de.decidir(de.Ventana(100,0,10,True),False,True),"NO_INICIAR")
    def test_restore(self):self.assertEqual(de.decidir(de.Ventana(100,0,10,True),True,False),"NO_INICIAR")
    def test_invalido(self):
        with self.assertRaises(ValueError):de.decidir(de.Ventana(1,2,0,True),True,True)

class Integrador(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.r=it.ejecutar()
    def test_gate(self):self.assertEqual(self.r["gate"],"PENDIENTE")
    def test_artefacto_distinto(self):self.assertEqual(self.r["candidato_distinto"],"ARTEFACTO_DISTINTO")
    def test_controles(self):self.assertEqual(set(self.r["controles"]),g.CHECKS)
    def test_requisitos(self):self.assertEqual((self.r["trazabilidad"]["requisitos"],self.r["trazabilidad"]["pasa"]),(10,5))
    def test_procedencia(self):self.assertEqual(self.r["controles"]["procedencia"],"BLOQUEADO")
    def test_sin_pase_global(self):self.assertEqual(sum(x=="PASA" for x in self.r["controles"].values()),8)
    def test_determinismo(self):self.assertEqual(self.r,it.ejecutar())

class Instantaneas(unittest.TestCase):
    ruta=Path(__file__).resolve().parents[1]/"fixtures"
    def leer(self,n):return json.loads((self.ruta/n).read_text())
    def normalizar(self,x):return json.loads(json.dumps(x))
    def test_arquitectura(self):
        from dataclasses import asdict
        self.assertEqual(self.leer("arquitectura.json"),{"nodos":[asdict(x) for x in d.NODOS],"flujos":[asdict(x) for x in d.FLUJOS]})
    def test_amenazas(self):
        import csv
        from dataclasses import asdict
        with (self.ruta/"amenazas.csv").open(newline="") as f:self.assertEqual(list(csv.DictReader(f)),[asdict(x) for x in st.AMENAZAS])
    def test_config(self):self.assertEqual(self.leer("config_declarativa.json"),cfg.BASE)
    def test_ci(self):self.assertEqual(self.leer("plan_ci.json"),ci.PLAN)
    def test_lock(self):self.assertEqual(self.leer("lock_avisos.json"),self.normalizar({"lock":sc.LOCK,"avisos":sc.AVISOS,"grafo":sb.GRAFO}))
    def test_build(self):
        ref=self.leer("referencia_build.json");f=ar.fuentes();z=ar.construir_zip(f)
        self.assertEqual((ref["bytes"],ref["declaracion"]),(len(z),po.declarar(f,z)))

if __name__=="__main__":unittest.main()
