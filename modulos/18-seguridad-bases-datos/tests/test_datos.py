from pathlib import Path
import sys,unittest,sqlite3,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
import modelo,motor,parametros,dinamica,busqueda,identidad,roles,rls,pool,restricciones,transacciones,concurrencia,vistas,orm,conexion,funciones,auditoria,presupuesto,respaldo,migracion,rag,analitica,errores,integrador
class DB(unittest.TestCase):
    def setUp(self):
        self.c=modelo.preparar()
        self.addCleanup(self.c.close)
class Modelo(DB):
    def test_fk(self):self.assertEqual(self.c.execute("PRAGMA foreign_keys").fetchone(),(1,))
    def test_filas(self):self.assertEqual(modelo.ejemplo()["filas"],[("A",3),("B",2)])
    def test_pk(self):
        with self.assertRaises(sqlite3.IntegrityError):self.c.execute("INSERT INTO documento VALUES('A',1,'x','borrador',1)")
    def test_estado(self):
        with self.assertRaises(sqlite3.IntegrityError):self.c.execute("UPDATE documento SET estado='otro' WHERE tenant='A'")
    def test_version(self):
        with self.assertRaises(sqlite3.IntegrityError):self.c.execute("UPDATE documento SET version=0 WHERE tenant='A'")
    def test_tenant(self):
        with self.assertRaises(sqlite3.IntegrityError):self.c.execute("INSERT INTO documento VALUES('X',1,'x','borrador',1)")
    def test_strict(self):
        with self.assertRaises(sqlite3.IntegrityError):self.c.execute("UPDATE documento SET version='texto' WHERE tenant='A'")
class Motor(unittest.TestCase):
    def test_plan(self):self.assertTrue(any("INDEX" in x for x in motor.observar("A",1)["plan"]))
    def test_misma_forma(self):self.assertEqual(motor.observar("A",1)["plan"],motor.observar("B",1)["plan"])
    def test_dato(self):self.assertNotEqual(motor.observar("A",1)["filas"],motor.observar("B",1)["filas"])
    def test_ausente(self):self.assertEqual(motor.observar("A",4)["filas"],[])
class Parametros(DB):
    def test_apostrofe(self):self.assertEqual(parametros.buscar(self.c,"A","O'Reilly y Cía"),[(1,"O'Reilly y Cía")])
    def test_otro(self):self.assertEqual(parametros.buscar(self.c,"B","O'Reilly y Cía"),[])
    def test_tipo(self):
        with self.assertRaises(ValueError):parametros.buscar(self.c,"A",1)
    def test_tenant(self):
        with self.assertRaises(ValueError):parametros.buscar(self.c,"C","x")
    def test_limite(self):
        with self.assertRaises(ValueError):parametros.buscar(self.c,"A","a"*81)
    def test_filas_intactas(self):
        parametros.buscar(self.c,"A","literal ' de aula");self.assertEqual(self.c.execute("SELECT count(*) FROM documento").fetchone(),(5,))
class Dinamica(DB):
    def test_desc(self):self.assertEqual([r[0] for r in dinamica.listar(self.c,"A","version","desc",2)],[3,1])
    def test_asc(self):self.assertEqual([r[0] for r in dinamica.listar(self.c,"B","id","asc",2)],[1,4])
    def test_orden(self):
        with self.assertRaises(ValueError):dinamica.construir("A","otro","asc",2)
    def test_direccion(self):
        with self.assertRaises(ValueError):dinamica.construir("A","id","otro",2)
    def test_estructura_no_texto(self):
        with self.assertRaises(ValueError):dinamica.construir("A",[],"asc",2)
    def test_bool(self):
        with self.assertRaises(ValueError):dinamica.construir("A","id","asc",True)
    def test_limite(self):
        with self.assertRaises(ValueError):dinamica.construir("A","id","asc",21)
class Busqueda(DB):
    def test_porcentaje(self):self.assertEqual(busqueda.buscar(self.c,"A","%"),[(2,"Plan 100%")])
    def test_guion(self):self.assertEqual(busqueda.buscar(self.c,"A","_"),[(3,"Plan_2026")])
    def test_escape(self):self.assertEqual(busqueda.patron("!"),"%!!%")
    def test_plan(self):self.assertEqual(len(busqueda.buscar(self.c,"A","Plan")),2)
    def test_ambito(self):self.assertEqual(busqueda.buscar(self.c,"B","Plan"),[])
    def test_vacio(self):
        with self.assertRaises(ValueError):busqueda.patron("")
class Identidad(unittest.TestCase):
    def test_actor(self):self.assertTrue(identidad.autorizado(identidad.resolver("ana","A"),"firmar","A"))
    def test_lector(self):self.assertFalse(identidad.autorizado(identidad.resolver("leo","A"),"firmar","A"))
    def test_otro_tenant(self):
        with self.assertRaises(PermissionError):identidad.resolver("ana","B")
    def test_revocado(self):
        with self.assertRaises(PermissionError):identidad.resolver("rev","A")
    def test_actor_no_texto(self):
        with self.assertRaises(PermissionError):identidad.resolver([],"A")
    def test_no_registrado(self):self.assertFalse(identidad.autorizado(identidad.Actor("x","A","autor"),"leer","A"))
    def test_rol_cambiado(self):self.assertFalse(identidad.autorizado(identidad.Actor("leo","A","autor"),"firmar","A"))
class Roles(unittest.TestCase):
    def test_select(self):self.assertTrue(roles.permite("api","select"))
    def test_ddl(self):self.assertFalse(roles.permite("api","ddl"))
    def test_grant(self):self.assertFalse(roles.permite("reporte","grant"))
    def test_runtime(self):self.assertTrue(roles.revisar("api",(False,False,False)))
    def test_super(self):self.assertFalse(roles.revisar("api",(True,False,False)))
    def test_bypass(self):self.assertFalse(roles.revisar("api",(False,True,False)))
    def test_owner(self):self.assertFalse(roles.revisar("owner",(False,False,False)))
class RLS(unittest.TestCase):
    def test_or(self):self.assertTrue(rls.politica("A",rls.Fila("A","borrador"),(True,False)))
    def test_and(self):self.assertFalse(rls.politica("A",rls.Fila("A","borrador"),(True,True),False))
    def test_sin_permisiva(self):self.assertFalse(rls.politica("A",rls.Fila("A","borrador"),()))
    def test_otro(self):self.assertFalse(rls.politica("A",rls.Fila("B","borrador"),(True,)))
    def test_sin_contexto(self):self.assertFalse(rls.politica(None,rls.Fila("A","borrador"),(True,)))
    def test_cambio(self):self.assertTrue(rls.cambio("A",rls.Fila("A","borrador"),rls.Fila("A","firmado")))
    def test_mover(self):self.assertFalse(rls.cambio("A",rls.Fila("A","borrador"),rls.Fila("B","borrador")))
class Pool(unittest.TestCase):
    def test_secuencia(self):self.assertEqual(pool.ejemplo(),{"primero":"A","entre":None,"segundo":"B","final":None})
    def test_error(self):
        p=pool.Pool()
        with self.assertRaises(RuntimeError):
            with p.transaccion("ana","A"):raise RuntimeError("aula")
        self.assertIsNone(p.contexto);self.assertFalse(p.activo)
    def test_otro(self):
        p=pool.Pool()
        with self.assertRaises(PermissionError):
            with p.transaccion("ana","B"):pass
        self.assertIsNone(p.contexto)
    def test_reentrada(self):
        p=pool.Pool()
        with p.transaccion("ana","A"):
            with self.assertRaises(RuntimeError):
                with p.transaccion("bea","B"):pass
            self.assertEqual(p.contexto,"A")
class Restricciones(DB):
    def test_valida(self):self.assertEqual(restricciones.agregar(self.c,"A",1,2),"PASA")
    def test_cruzada(self):self.assertEqual(restricciones.agregar(self.c,"A",4,1),"DENEGADO")
    def test_duplicada(self):self.assertEqual(restricciones.agregar(self.c,"B",1,1),"DENEGADO")
    def test_integridad(self):self.assertEqual(self.c.execute("PRAGMA foreign_key_check").fetchall(),[])
    def test_no_positivo(self):self.assertEqual(restricciones.agregar(self.c,"A",1,0),"DENEGADO")
class Transacciones(DB):
    def test_firma(self):self.assertEqual(transacciones.firmar(self.c,identidad.resolver("ana","A"),1,1),"PASA")
    def test_actor_ausente(self):self.assertEqual(transacciones.firmar(self.c,None,1,1),"DENEGADO")
    def test_lectura(self):self.assertEqual(transacciones.firmar(self.c,identidad.resolver("leo","A"),1,1),"DENEGADO")
    def test_rollback(self):
        with self.assertRaises(RuntimeError):transacciones.firmar(self.c,identidad.resolver("ana","A"),1,1,True)
        self.assertEqual(transacciones.estado(self.c,"A",1),("borrador",1))
        self.assertEqual(self.c.execute("SELECT count(*) FROM evento").fetchone(),(0,))
    def test_no_otro(self):
        self.assertEqual(transacciones.firmar(self.c,identidad.resolver("ana","A"),4,1),"NO_APLICADO")
        self.assertEqual(transacciones.estado(self.c,"B",4),("borrador",1))
    def test_repetir(self):
        a=identidad.resolver("ana","A");transacciones.firmar(self.c,a,1,1)
        self.assertEqual(transacciones.firmar(self.c,a,1,1),"NO_APLICADO")
        self.assertEqual(self.c.execute("SELECT count(*) FROM evento").fetchone(),(1,))
    def test_ya_firmado(self):self.assertEqual(transacciones.firmar(self.c,identidad.resolver("ana","A"),3,2),"NO_APLICADO")
    def test_bool(self):
        with self.assertRaises(ValueError):transacciones.firmar(self.c,identidad.resolver("ana","A"),True,1)
class Concurrencia(unittest.TestCase):
    def test_lecturas(self):self.assertEqual(concurrencia.ejecutar()["lecturas"],[1,1])
    def test_cas(self):self.assertEqual(concurrencia.ejecutar()["actualizaciones"],[1,0])
    def test_version(self):self.assertEqual(concurrencia.ejecutar()["final"],2)
class Vistas(unittest.TestCase):
    def test_columnas(self):self.assertEqual(vistas.ejemplo()["columnas"],["id","estado"])
    def test_filas(self):self.assertEqual(vistas.ejemplo()["filas"],[(1,"borrador"),(2,"borrador"),(3,"firmado")])
class ORM(DB):
    def test_resumen(self):self.assertEqual(set(orm.Repositorio(self.c).obtener(identidad.resolver("ana","A"),1)),{"id","titulo","estado"})
    def test_otro(self):self.assertIsNone(orm.Repositorio(self.c).obtener(identidad.resolver("ana","A"),4))
    def test_B(self):self.assertEqual(orm.Repositorio(self.c).obtener(identidad.resolver("bea","B"),4)["titulo"],"Exclusivo B")
    def test_actor_ausente(self):
        with self.assertRaises(PermissionError):orm.Repositorio(self.c).obtener(None,1)
    def test_id(self):
        with self.assertRaises(ValueError):orm.Repositorio(self.c).obtener(identidad.resolver("ana","A"),0)
class Conexion(unittest.TestCase):
    def test_base(self):self.assertEqual(conexion.revisar(conexion.BASE),[])
    def test_tls(self):self.assertIn("tls",conexion.revisar({**conexion.BASE,"tls":"require"}))
    def test_ca(self):self.assertIn("ca_validada",conexion.revisar({**conexion.BASE,"ca_validada":False}))
    def test_pool(self):self.assertIn("pool_max",conexion.revisar({**conexion.BASE,"pool_max":100}))
    def test_timeout(self):self.assertIn("timeout_ms",conexion.revisar({**conexion.BASE,"timeout_ms":0}))
    def test_secret(self):self.assertIn("secreto",conexion.revisar({**conexion.BASE,"secreto":"otro"}))
class Funciones(unittest.TestCase):
    def test_base(self):self.assertEqual(funciones.revisar(funciones.BASE),[])
    def test_public(self):self.assertIn("public",funciones.revisar({**funciones.BASE,"public_execute":True}))
    def test_esquema(self):self.assertIn("search_path",funciones.revisar({**funciones.BASE,"schemas":("public",)}))
    def test_write(self):self.assertIn("search_path",funciones.revisar({**funciones.BASE,"writable":("app",)}))
    def test_owner(self):self.assertIn("owner",funciones.revisar({**funciones.BASE,"owner":"api"}))
class Auditoria(unittest.TestCase):
    def test_claves(self):self.assertEqual(set(json.loads(auditoria.ejemplo())),{"actor","tenant","operacion","resultado","correlacion"})
    def test_actor(self):
        with self.assertRaises(ValueError):auditoria.evento("otro","leer","PASA",1)
    def test_correlacion(self):
        with self.assertRaises(ValueError):auditoria.evento("ana","leer","PASA",True)
    def test_estado(self):
        with self.assertRaises(ValueError):auditoria.evento("ana","leer","otro",1)
class Presupuesto(unittest.TestCase):
    def test_borde(self):self.assertTrue(presupuesto.admitir(100,50,31,5))
    def test_limite(self):self.assertFalse(presupuesto.admitir(101,50,31,5))
    def test_ids(self):self.assertFalse(presupuesto.admitir(100,51,31,5))
    def test_ventana(self):self.assertFalse(presupuesto.admitir(100,50,32,5))
    def test_concurrentes(self):self.assertFalse(presupuesto.admitir(100,50,31,6))
    def test_bool(self):self.assertFalse(presupuesto.admitir(True,50,31,5))
class Respaldo(unittest.TestCase):
    def test_copia(self):self.assertTrue(respaldo.ejemplo()["restaurado"])
    def test_cambio(self):self.assertTrue(respaldo.ejemplo()["origen_cambio"])
    def test_independencia(self):self.assertTrue(respaldo.ejemplo()["copia_independiente"])
class Migracion(DB):
    def test_rollback(self):
        with self.assertRaises(RuntimeError):migracion.migrar(self.c,True)
        self.assertNotIn("revision",migracion.columnas(self.c))
    def test_columna(self):
        migracion.migrar(self.c);self.assertIn("revision",migracion.columnas(self.c))
    def test_filas(self):
        migracion.migrar(self.c);self.assertEqual(self.c.execute("SELECT count(*) FROM documento WHERE revision='v1'").fetchone(),(5,))
class RAG(DB):
    def test_a(self):self.assertEqual(rag.recuperar(self.c,identidad.resolver("ana","A"),"seguridad presupuesto",3),[(1,1,1),(2,1,1)])
    def test_b(self):self.assertEqual(rag.recuperar(self.c,identidad.resolver("bea","B"),"seguridad presupuesto",3),[(1,1,2)])
    def test_limite(self):self.assertEqual(len(rag.recuperar(self.c,identidad.resolver("ana","A"),"seguridad presupuesto",1)),1)
    def test_vacio(self):self.assertEqual(rag.recuperar(self.c,identidad.resolver("ana","A"),"exclusivo",3),[])
    def test_rechazo(self):
        with self.assertRaises(ValueError):rag.recuperar(self.c,identidad.resolver("ana","A"),"seguridad",0)
class Analitica(DB):
    def test_grupo(self):self.assertEqual(analitica.resumen(self.c,identidad.resolver("ana","A"),2),[("borrador",2)])
    def test_vacio(self):self.assertEqual(analitica.resumen(self.c,identidad.resolver("ana","A"),4),[])
    def test_uno(self):self.assertEqual(analitica.resumen(self.c,identidad.resolver("ana","A"),1),[("borrador",2),("firmado",1)])
class Errores(unittest.TestCase):
    def test_serializacion(self):self.assertEqual(errores.traducir("40001"),(503,"REINTENTO_TRANSACCION"))
    def test_deadlock(self):self.assertEqual(errores.traducir("40P01"),(503,"REINTENTO_TRANSACCION"))
    def test_violacion(self):self.assertEqual(errores.traducir("23505"),(409,"CONFLICTO"))
    def test_denegado(self):self.assertEqual(errores.traducir("42501"),(403,"DENEGADO"))
    def test_desconocido(self):self.assertEqual(errores.traducir("otro"),(500,"ERROR"))
class Integrador(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.r=integrador.ejecutar()
    def test_total(self):self.assertEqual(self.r["total"],15)
    def test_pasa(self):self.assertEqual(self.r["locales_pasan"],10)
    def test_gate(self):self.assertEqual(self.r["gate"],"PENDIENTE")
    def test_pg(self):self.assertEqual(self.r["controles"]["rls_postgresql"],"NO_EJECUTADO")
    def test_tls(self):self.assertEqual(self.r["controles"]["tls_hba"],"NO_EJECUTADO")
class Matriz(DB):
    def test_lecturas_por_actor_recurso(self):
        # 3 actores activos × 4 posibles ids = 12 celdas independientes.
        esperado={"ana":{1,2,3},"bea":{1,4},"leo":{1,2,3}}
        r=orm.Repositorio(self.c)
        for nombre,ids in esperado.items():
            a=identidad.resolver(nombre,identidad.ACTORES[nombre].tenant)
            for i in range(1,5):
                with self.subTest(actor=nombre,id=i):
                    self.assertEqual(r.obtener(a,i) is not None,i in ids)
    def test_fk_compuesta_matriz(self):
        for tenant,ids in (("A",{1,2,3}),("B",{1,4})):
            for i in range(1,5):
                with self.subTest(tenant=tenant,id=i):
                    self.assertEqual(restricciones.agregar(self.c,tenant,i,9),"PASA" if i in ids else "DENEGADO")
    def test_rls_modelo_matriz(self):
        # 3 ámbitos (incluido None) × 2 filas × 2 permisos × 2 restricciones = 24.
        for tenant in ("A","B",None):
            for fila in ("A","B"):
                for permite in (False,True):
                    for restringe in (False,True):
                        with self.subTest(tenant=tenant,fila=fila,permite=permite,restringe=restringe):
                            self.assertEqual(rls.politica(tenant,rls.Fila(fila,"borrador"),(permite,),restringe),
                                             tenant==fila and permite and restringe)
    def test_parametros_matriz_titulos(self):
        for t,id,titulo in self.c.execute("SELECT tenant,id,titulo FROM documento ORDER BY tenant,id").fetchall():
            for ambito in ("A","B"):
                with self.subTest(tenant=t,id=id,ambito=ambito):
                    self.assertEqual(parametros.buscar(self.c,ambito,titulo),[(id,titulo)] if t==ambito else [])
    def test_dinamica_cada_opcion(self):
        for t in ("A","B"):
            for campo in ("id","titulo","version"):
                for d in ("asc","desc"):
                    with self.subTest(t=t,campo=campo,d=d):
                        filas=dinamica.listar(self.c,t,campo,d,20)
                        self.assertEqual({i for i,_,_ in filas},{1,2,3} if t=="A" else {1,4})
    def test_firmas_matriz(self):
        for nombre in ("ana","bea","leo"):
            for i in (1,2,3,4):
                with self.subTest(actor=nombre,id=i):
                    c=modelo.preparar()
                    try:
                        a=identidad.resolver(nombre,identidad.ACTORES[nombre].tenant)
                        esperado="DENEGADO" if nombre=="leo" else ("PASA" if i in ({1,2} if nombre=="ana" else {1,4}) else "NO_APLICADO")
                        otro="B" if a.tenant=="A" else "A"
                        antes=c.execute("SELECT id,estado,version FROM documento WHERE tenant=? ORDER BY id",(otro,)).fetchall()
                        self.assertEqual(transacciones.firmar(c,a,i,1),esperado)
                        self.assertEqual(c.execute("SELECT id,estado,version FROM documento WHERE tenant=? ORDER BY id",(otro,)).fetchall(),antes)
                        self.assertEqual(c.execute("SELECT count(*) FROM evento").fetchone()[0],int(esperado=="PASA"))
                    finally:c.close()
class Instantaneas(DB):
    def test_documentos(self):
        import csv
        p=Path(__file__).resolve().parents[1]/"fixtures/documentos.csv"
        with p.open() as f:
            esperado=[(x["tenant"],int(x["id"]),x["titulo"],x["estado"],int(x["version"])) for x in csv.DictReader(f)]
        self.assertEqual(self.c.execute("SELECT tenant,id,titulo,estado,version FROM documento ORDER BY tenant,id").fetchall(),esperado)
    def test_actores(self):
        import csv
        p=Path(__file__).resolve().parents[1]/"fixtures/actores.csv"
        with p.open() as f:
            esperado={x["nombre"]:(x["tenant"],x["rol"],x["activo"]=="true") for x in csv.DictReader(f)}
        self.assertEqual({k:(v.tenant,v.rol,v.activo) for k,v in identidad.ACTORES.items()},esperado)
    def test_controles(self):
        p=Path(__file__).resolve().parents[1]/"fixtures/controles.json"
        self.assertEqual(integrador.ejecutar(),json.loads(p.read_text()))
