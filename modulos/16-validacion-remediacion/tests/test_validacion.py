import sys,unittest,json,sqlite3
from pathlib import Path
from datetime import datetime,timedelta
from dataclasses import replace
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
import alcance as a, contratos as o, cobertura as cov, entrada as en, permisos as pe, flujo as fl
import auditoria as au, repositorio as db, app, idempotencia as idem, cache_control as cc, cuotas as cu
import restauracion as res, evidencia as ev, retest as re, cambio as ca, integrador as it

class Alcance(unittest.TestCase):
    def setUp(self):
        self.t=datetime(2026,12,20,12,tzinfo=a.UTC)
        self.a=a.Alcance(a.LAB,self.t,self.t+timedelta(hours=1),frozenset({"leer"}),True,"r1")
    def ver(self,**kw):
        d=dict(a=self.a,destino=a.LAB,operacion="leer",ahora=self.t,revision="r1");d.update(kw)
        return a.verificar(**d)
    def test_inicio(self):self.assertTrue(self.ver())
    def test_fin(self):self.assertFalse(self.ver(ahora=self.a.hasta))
    def test_antes(self):self.assertFalse(self.ver(ahora=self.t-timedelta(seconds=1)))
    def test_hora_ingenua(self):self.assertFalse(self.ver(ahora=self.t.replace(tzinfo=None)))
    def test_revision(self):self.assertFalse(self.ver(revision="r2"))
    def test_fuera_destino(self):self.assertFalse(self.ver(destino="otro"))
    def test_operacion(self):self.assertFalse(self.ver(operacion="retest"))
    def test_no_aprobado(self):self.assertFalse(self.ver(a=replace(self.a,aprobado=False)))
    def test_extra(self):self.assertFalse(self.ver(a=replace(self.a,operaciones=frozenset({"leer","otra"}))))

class Contratos(unittest.TestCase):
    def setUp(self):
        self.c=o.Contrato("C-1",404,0,1,frozenset({"error"}))
        self.r=o.Resultado(404,0,1,frozenset({"error"}))
    def test_pasa(self):self.assertEqual(o.evaluar(self.c,self.r)["veredicto"],"PASA")
    def test_status(self):self.assertEqual(o.evaluar(self.c,replace(self.r,estado=200))["fallos"],["estado"])
    def test_cambios(self):self.assertEqual(o.evaluar(self.c,replace(self.r,cambios=1))["fallos"],["cambios"])
    def test_eventos(self):self.assertEqual(o.evaluar(self.c,replace(self.r,eventos=0))["fallos"],["eventos"])
    def test_campos(self):self.assertEqual(o.evaluar(self.c,replace(self.r,campos=frozenset({"error","titulo"})))["fallos"],["campos"])
    def test_ausente(self):self.assertEqual(o.evaluar(self.c,None)["veredicto"],"NO_EJECUTADO")

class Cobertura(unittest.TestCase):
    def test_fracciones(self):
        x=cov.ejemplo();self.assertEqual((x["cobertura"],x["pasa_sobre_ejecutados"],x["pasa_sobre_plan"]),(.6,2/3,.4))
    def test_cero(self):self.assertIsNone(cov.medir([], {})["cobertura"])
    def test_sin_ejecucion(self):self.assertIsNone(cov.medir(["a"],{})["pasa_sobre_ejecutados"])
    def test_bloqueo(self):self.assertEqual(cov.medir(["a"],{"a":"BLOQUEADO"})["ejecutados"],0)
    def test_duplicado(self):
        with self.assertRaises(ValueError):cov.medir(["a","a"],{})
    def test_ajeno(self):
        with self.assertRaises(ValueError):cov.medir(["a"],{"b":"PASA"})
    def test_estado(self):
        with self.assertRaises(ValueError):cov.medir(["a"],{"a":"OK"})

class Entrada(unittest.TestCase):
    def test_bien(self):self.assertEqual(en.ejemplo()["version"],1)
    def test_nfc(self):self.assertEqual(en.texto("Cafe\u0301"),"Café")
    def test_limite(self):self.assertEqual(len(en.texto("a"*80)),80)
    def test_max_bytes(self):
        with self.assertRaises(ValueError):en.carga(b" "*1025)
    def test_codificacion(self):
        with self.assertRaises(ValueError):en.carga(b"\xff")
    def test_duplicado(self):
        with self.assertRaises(ValueError):en.carga(b'{"id":"D-1","id":"D-2","titulo":"A","version":1}')
    def test_titulo_control(self):
        with self.assertRaises(ValueError):en.texto("a\n")
    def test_surrogate(self):
        with self.assertRaises(ValueError):en.texto("\ud800")
    def test_margen(self):
        with self.assertRaises(ValueError):en.texto(" A")
    def test_identidad(self):
        with self.assertRaises(ValueError):en.identificador("a")
    def test_vacio(self):
        with self.assertRaises(ValueError):en.texto("")
    def test_longitud(self):
        with self.assertRaises(ValueError):en.texto("a"*81)
    def test_nan(self):
        with self.assertRaises(ValueError):en.carga(b'{"id":"D-1","titulo":"A","version":NaN}')
    def test_exceso_campo(self):
        with self.assertRaises(ValueError):en.carga(b'{"id":"D-1","titulo":"A","version":1,"tenant":"B"}')
    def test_bool(self):
        with self.assertRaises(ValueError):en.carga(b'{"id":"D-1","titulo":"A","version":true}')
    def test_decimal(self):
        with self.assertRaises(ValueError):en.carga(b'{"id":"D-1","titulo":"A","version":1.0}')
    def test_cero(self):
        with self.assertRaises(ValueError):en.carga(b'{"id":"D-1","titulo":"A","version":0}')

class Permisos(unittest.TestCase):
    def test_matriz(self):
        # Oráculo explícito por sujeto, estado y acciones. No llama a permitido para construirlo.
        tabla={
          "ANA":[{"leer","enviar"},{"leer"},{"leer"},{"leer"}],
          "BETO":[set(),{"leer","aprobar"},{"leer","archivar"},set()],
          "CLARA":[set(),set(),{"leer"},set()],
          "DANI":[set(),set(),set(),set()],
          "ELI":[set(),set(),set(),set()],
        }
        for actor,s in pe.sujetos().items():
            for i,estado in enumerate(("borrador","revision","aprobado","archivado")):
                r=pe.Recurso("D-1","A","ANA",estado)
                for accion in ("leer","enviar","aprobar","archivar"):
                    with self.subTest(actor=actor,estado=estado,accion=accion):
                        self.assertEqual(pe.permitido(s,r,accion),accion in tabla[actor][i])
    def test_revision_propia(self):
        s=pe.Sujeto("ANA","A","revisor")
        self.assertFalse(pe.permitido(s,pe.Recurso("D-1","A","ANA","revision"),"aprobar"))
    def test_rol_desconocido(self):
        self.assertFalse(pe.permitido(pe.Sujeto("ANA","A","inexistente"),pe.Recurso("D-1","A","ANA","aprobado"),"leer"))
    def test_estado_desconocido(self):
        self.assertFalse(pe.permitido(pe.sujetos()["ANA"],pe.Recurso("D-1","A","ANA","otro"),"leer"))
    def test_accion_desconocida(self):
        self.assertFalse(pe.permitido(pe.sujetos()["ANA"],pe.Recurso("D-1","A","ANA","borrador"),"otra"))
    def test_tenant_b(self):
        self.assertTrue(pe.permitido(pe.sujetos()["DANI"],pe.Recurso("D-1","B","DANI","aprobado"),"leer"))

class Flujo(unittest.TestCase):
    def setUp(self):self.s=pe.sujetos()["BETO"];self.r=pe.Recurso("D-1","A","ANA","revision")
    def test_valido(self):self.assertEqual(fl.decidir(self.s,self.r,"aprobar",2,2),(200,"aprobado"))
    def test_version_obsoleta(self):self.assertEqual(fl.decidir(self.s,self.r,"aprobar",1,2),(409,None))
    def test_bool(self):self.assertEqual(fl.decidir(self.s,self.r,"aprobar",True,1),(400,None))
    def test_no_autorizado(self):self.assertEqual(fl.decidir(pe.sujetos()["CLARA"],self.r,"aprobar",2,2),(404,None))
    def test_fuera_orden(self):self.assertEqual(fl.decidir(self.s,replace(self.r,estado="borrador"),"aprobar",2,2),(404,None))

class Auditoria(unittest.TestCase):
    def setUp(self):self.e=au.evento("C-1","ANA","A","leer","denegado",0)
    def test_campos(self):self.assertEqual(set(json.loads(au.serializar(self.e))),au.CAMPOS)
    def test_sin_extra(self):
        with self.assertRaises(ValueError):au.serializar({**self.e,"titulo":"dato"})
    def test_actor_invalido(self):
        with self.assertRaises(ValueError):au.evento("C-1","a","A","leer","denegado",0)
    def test_enum(self):
        with self.assertRaises(ValueError):au.serializar({**self.e,"resultado":"otro"})
    def test_version(self):
        with self.assertRaises(ValueError):au.serializar({**self.e,"version":True})

class Repositorio(unittest.TestCase):
    def setUp(self):self.c=db.preparar();self.addCleanup(self.c.close)
    def test_tenant_compuesto(self):
        self.assertEqual(db.buscar(self.c,"A","D-1")[1],"Informe A");self.assertEqual(db.buscar(self.c,"B","D-1")[1],"Informe B")
    def test_ausente(self):self.assertIsNone(db.buscar(self.c,"A","D-2"))
    def test_fk(self):
        with self.assertRaises(sqlite3.IntegrityError):self.c.execute("INSERT INTO documento VALUES(?,?,?,?,?,?)",("A","D-3","DANI","X","borrador",1))
    def test_check_estado(self):
        with self.assertRaises(sqlite3.IntegrityError):self.c.execute("UPDATE documento SET estado=? WHERE tenant=? AND id=?",("otro","A","D-1"))
    def test_check_version(self):
        with self.assertRaises(sqlite3.IntegrityError):self.c.execute("UPDATE documento SET version=? WHERE tenant=? AND id=?",(0,"A","D-1"))
    def test_cas(self):
        r,_,v=db.buscar(self.c,"A","D-1");self.assertTrue(db.actualizar(self.c,r,v,"revision"));self.assertFalse(db.actualizar(self.c,r,v,"revision"))
    def test_b_no_cambia(self):
        b=db.buscar(self.c,"B","D-1")
        r,_,v=db.buscar(self.c,"A","D-1");db.actualizar(self.c,r,v,"revision")
        self.assertEqual(b,db.buscar(self.c,"B","D-1"))

class Aplicacion(unittest.TestCase):
    def setUp(self):
        self.p=app.Portal();self.addCleanup(self.p.cerrar)
    def test_lector_borrador(self):
        self.assertEqual(self.p.operar("CLARA","D-1","leer"),(404,{"error":"no disponible"}))
    def test_fuera_tenant_igual_ausente(self):
        self.assertEqual(self.p.operar("ANA","D-2","leer"),self.p.operar("ANA","D-3","leer"))
    def test_actor_desconocido(self):self.assertEqual(self.p.operar("X","D-1","leer")[0],404)
    def test_entrada(self):self.assertEqual(self.p.operar("ANA","d-1","leer")[0],400)
    def test_denegacion_estado(self):
        antes=self.p.estado();self.p.operar("CLARA","D-1","enviar",1);self.assertEqual(self.p.estado(),antes)
    def test_denegacion_evento(self):
        self.p.operar("CLARA","D-1","leer")
        e=json.loads(self.p.eventos()[0][0]);self.assertEqual((e["resultado"],e["version"]),("denegado",0));self.assertNotIn("titulo",e)
    def test_tenant_colision(self):
        self.assertEqual(self.p.operar("DANI","D-1","leer")[1]["titulo"],"Informe B")
    def test_workflow(self):
        self.assertEqual(self.p.operar("ANA","D-1","enviar",1),(200,{"id":"D-1","estado":"revision","version":2}))
        self.assertEqual(self.p.operar("BETO","D-1","aprobar",2)[0],200)
        self.assertEqual(self.p.operar("CLARA","D-1","leer")[1]["titulo"],"Informe A")
    def test_conflicto(self):
        self.p.operar("ANA","D-1","enviar",1)
        antes=self.p.estado()
        self.assertEqual(self.p.operar("BETO","D-1","aprobar",1)[0],409);self.assertEqual(antes,self.p.estado())
    def test_fallo_rollback(self):
        self.p.operar("ANA","D-1","enviar",1)
        antes=self.p.estado();eventos=self.p.eventos()
        self.assertEqual(self.p.operar("BETO","D-1","aprobar",2,True)[0],503)
        self.assertEqual(antes,self.p.estado());self.assertEqual(eventos,self.p.eventos())
        self.assertEqual(self.p.operar("BETO","D-1","aprobar",2)[0],200)
    def test_evento_exito(self):
        self.p.operar("ANA","D-1","enviar",1)
        e=json.loads(self.p.eventos()[0][0]);self.assertEqual((e["resultado"],e["version"]),("permitido",2))
    def test_inactivo(self):
        self.p.operar("ANA","D-1","enviar",1)
        self.assertEqual(self.p.operar("ELI","D-1","aprobar",2)[0],404)
    def test_version_tipo(self):
        self.assertEqual(self.p.operar("ANA","D-1","enviar",True)[0],400)
    def test_archivo(self):
        self.p.operar("ANA","D-1","enviar",1);self.p.operar("BETO","D-1","aprobar",2)
        self.assertEqual(self.p.operar("BETO","D-1","archivar",3)[0],200)
        self.assertEqual(self.p.operar("CLARA","D-1","leer")[0],404)
    def test_transaccion_no_abierta(self):
        self.p.operar("ANA","D-1","leer");self.assertFalse(self.p.c.in_transaction)

class Idempotencia(unittest.TestCase):
    def setUp(self):
        self.l=idem.Libro();self.s={"id":"D-1","accion":"enviar","version":1}
    def guardar(self):self.l.guardar("A","ANA","K",self.s,(200,2),True)
    def test_nuevo(self):self.assertEqual(self.l.consultar("A","ANA","K",self.s,True),("NUEVO",None))
    def test_repetir(self):
        self.guardar();self.assertEqual(self.l.consultar("A","ANA","K",self.s,True),("REPETIR",(200,2)))
    def test_conflicto(self):
        self.guardar();self.assertEqual(self.l.consultar("A","ANA","K",{**self.s,"version":2},True),("CONFLICTO",None))
    def test_otro_tenant(self):
        self.guardar();self.assertEqual(self.l.consultar("B","DANI","K",self.s,True),("NUEVO",None))
    def test_revocacion(self):
        self.guardar();self.assertEqual(self.l.consultar("A","ANA","K",self.s,False),("DENEGADO",None))
    def test_doble_guardado(self):
        self.guardar()
        with self.assertRaises(ValueError):self.guardar()
    def test_hash_orden(self):self.assertEqual(idem.resumen(self.s),idem.resumen(dict(reversed(list(self.s.items())))))
    def test_version_bool(self):
        with self.assertRaises(ValueError):idem.resumen({**self.s,"version":True})

class Cache(unittest.TestCase):
    def setUp(self):
        self.c=cc.Cache();self.s=pe.sujetos()["ANA"];self.r=pe.Recurso("D-1","A","ANA","aprobado")
        self.c.poner(self.s,self.r,2,"p1","Informe A")
    def test_hit(self):self.assertEqual(self.c.obtener(self.s,self.r,2,"p1"),"Informe A")
    def test_revocacion(self):self.assertIsNone(self.c.obtener(replace(self.s,activo=False),self.r,2,"p1"))
    def test_tenant(self):self.assertIsNone(self.c.obtener(pe.sujetos()["DANI"],self.r,2,"p1"))
    def test_version(self):self.assertIsNone(self.c.obtener(self.s,self.r,3,"p1"))
    def test_politica(self):self.assertIsNone(self.c.obtener(self.s,self.r,2,"p2"))
    def test_actor(self):self.assertIsNone(self.c.obtener(pe.sujetos()["CLARA"],self.r,2,"p1"))
    def test_invalidar(self):
        self.assertEqual(self.c.invalidar("A","D-1"),1);self.assertIsNone(self.c.obtener(self.s,self.r,2,"p1"))
    def test_no_poner(self):self.assertFalse(self.c.poner(pe.sujetos()["DANI"],self.r,2,"p1","Informe A"))

class Cuotas(unittest.TestCase):
    def setUp(self):self.p=cu.Presupuesto(3,10)
    def test_consume(self):self.assertEqual(self.p.consumir("A",0,3),(True,0))
    def test_no_saldo(self):
        self.p.consumir("A",0,3);self.assertEqual(self.p.consumir("A",1),(False,0))
    def test_otro(self):
        self.p.consumir("A",0,3);self.assertEqual(self.p.consumir("B",1,2),(True,1))
    def test_ventana(self):
        self.p.consumir("A",0,3);self.assertEqual(self.p.consumir("A",10,3),(True,0))
    def test_reloj(self):
        self.p.consumir("A",3)
        with self.assertRaises(ValueError):self.p.consumir("A",2)
    def test_costo(self):
        with self.assertRaises(ValueError):self.p.consumir("A",0,0)
    def test_limite(self):
        with self.assertRaises(ValueError):cu.Presupuesto(0,10)

class Restauracion(unittest.TestCase):
    def test_ejemplo(self):self.assertEqual(res.ejemplo(),dict(integridad=True,copia_conserva=True,difiere_origen=True,aislamiento=True))
    def test_copia_independiente(self):
        c=db.preparar();self.addCleanup(c.close);b=res.copiar(c);self.addCleanup(b.close)
        self.assertEqual(db.huella_estado(c),db.huella_estado(b))
        b.execute("UPDATE documento SET version=2 WHERE tenant='A' AND id='D-1'")
        self.assertEqual(db.buscar(c,"A","D-1")[2],1)
    def test_integridad_referencia(self):
        c=db.preparar();self.addCleanup(c.close);self.assertTrue(res.comprobar(c))

class Evidencia(unittest.TestCase):
    def setUp(self):self.f={"caso":"C-1","revision":"v2","contrato":"R","observacion":"404","resultado":"PASA"}
    def test_orden(self):self.assertEqual(ev.digest(self.f),ev.digest(dict(reversed(list(self.f.items())))))
    def test_diferente(self):self.assertNotEqual(ev.digest(self.f),ev.digest({**self.f,"resultado":"FALLA"}))
    def test_verificar(self):self.assertTrue(ev.verificar([self.f],ev.manifiesto([self.f])))
    def test_perdida(self):self.assertFalse(ev.verificar([],ev.manifiesto([self.f])))
    def test_duplicado(self):
        with self.assertRaises(ValueError):ev.manifiesto([self.f,self.f])
    def test_extra(self):
        with self.assertRaises(ValueError):ev.manifiesto([{**self.f,"extra":"x"}])

class Retest(unittest.TestCase):
    def setUp(self):
        self.a=dict(caso="C",contrato="R",fixture="F",alcance="LAB",revision="v1",resultado="FALLA",procedencia="observado")
        self.b={**self.a,"revision":"v2","resultado":"PASA"}
    def test_cierre(self):self.assertEqual(re.resolver(self.a,self.b,"v1","v2",["PASA"]),"VERIFICADO_LAB")
    def test_simulado(self):self.assertEqual(re.resolver({**self.a,"procedencia":"simulado"},self.b,"v1","v2",["PASA"]),"DEMOSTRACION")
    def test_conflicto_fixture(self):self.assertEqual(re.resolver(self.a,{**self.b,"fixture":"F2"},"v1","v2",["PASA"]),"NO_COMPARABLE")
    def test_regresion(self):self.assertEqual(re.resolver(self.a,self.b,"v1","v2",["FALLA"]),"REGRESION")
    def test_no_ejecutado(self):self.assertEqual(re.resolver(self.a,self.b,"v1","v2",["BLOQUEADO"]),"PENDIENTE")
    def test_persiste(self):self.assertEqual(re.resolver(self.a,{**self.b,"resultado":"FALLA"},"v1","v2",["PASA"]),"PERSISTE")
    def test_sin_baseline(self):self.assertEqual(re.resolver({**self.a,"resultado":"PASA"},self.b,"v1","v2",["PASA"]),"SIN_FALLA_BASELINE")
    def test_no_revision(self):self.assertEqual(re.resolver(self.a,self.b,"v1","v3",["PASA"]),"NO_COMPARABLE")

class Cambio(unittest.TestCase):
    def setUp(self):self.c={k:"PASA" for k in ca.REQUERIDOS}
    def test_candidato(self):self.assertEqual(ca.puerta(self.c,"abc","abc"),"CANDIDATO_A_APROBACION")
    def test_falla(self):self.assertEqual(ca.puerta({**self.c,"restore":"FALLA"},"abc","abc"),"DETENER")
    def test_incompleto(self):self.assertEqual(ca.puerta({},"abc","abc"),"INCOMPLETO")
    def test_bloqueado(self):self.assertEqual(ca.puerta({**self.c,"restore":"BLOQUEADO"},"abc","abc"),"PENDIENTE")
    def test_hash(self):self.assertEqual(ca.puerta(self.c,"abc","def"),"ARTEFACTO_DISTINTO")
    def test_excepcion(self):self.assertEqual(ca.puerta(self.c,"abc","abc",True),"REVISION_HUMANA")

class Integrador(unittest.TestCase):
    def test_todos(self):
        r=it.ejecutar();self.assertEqual((r["resumen"]["plan"],r["resumen"]["pasa"]),(12,12))
    def test_manifest(self):
        r=it.ejecutar();self.assertTrue(ev.verificar(r["casos"],r["manifiesto"]))
    def test_repetible(self):self.assertEqual(it.ejecutar(),it.ejecutar())

class Expediente(unittest.TestCase):
    def test_baseline_simulada(self):
        from expediente import construir
        r=construir()
        self.assertEqual([x["estado"] for x in r["comparaciones"]],["DEMOSTRACION"]*3)
    def test_compuerta_pendiente(self):
        from expediente import construir
        self.assertEqual(construir()["decision"],"PENDIENTE")
    def test_fixture_no_comparable(self):
        from unittest.mock import patch,Mock
        import expediente
        baseline=json.loads(expediente.FIXTURE.read_text())
        baseline["fixture"]="F-OTRO"
        archivo=Mock();archivo.read_text.return_value=json.dumps(baseline)
        with patch.object(expediente,"FIXTURE",archivo):
            r=expediente.construir()
            self.assertEqual([x["estado"] for x in r["comparaciones"]],["NO_COMPARABLE"]*3)
    def test_regresiones_observadas(self):
        from expediente import construir
        self.assertEqual(construir()["controles"]["regresion"],"PASA")

if __name__=="__main__":unittest.main()
