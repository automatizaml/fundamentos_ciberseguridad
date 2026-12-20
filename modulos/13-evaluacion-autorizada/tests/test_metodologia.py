import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "codigo"))
import unittest
from dataclasses import replace
from datetime import date, timedelta
from fractions import Fraction
from concurrent.futures import ThreadPoolExecutor
from alcance import ejemplo, Solicitud, Accion, T0, Alcance
from cambios import proponer, activar
from amenazas import Nodo, Flujo, revisar as flujos, ejemplo as mapa
from matriz import Estado, Caso, Resultado, resumir, demo as matriz_demo
from muestreo import prob_omitir, n_minimo, muestra
from oraculos import Observacion, evaluar
from presupuesto import Guardia, Limites
from evidencia import sha, sintetizar, manifiesto, verificar
from configuracion import Regla, revisar
from triage import Alerta, agrupar, metricas
from prioridad import Contexto, priorizar
from flujo import Hallazgo, Fase, confirmar, declarar, retest
from base_datos import crear, editar, vista, demo as db_demo
from http_local import ejecutar as http
from metricas import wilson, Ticket, resumen
from reporte import Fila, exportar
from integrador import ejecutar
import json, csv, io


class AlcanceTest(unittest.TestCase):
    def setUp(self):
        self.a = ejemplo()
        self.s = Solicitud("evaluador-a","portal-lab",Accion.PROBAR,T0)
    def test_permitido(self): self.assertEqual(self.a.decidir(self.s),(True,"permitido"))
    def test_actor(self): self.assertFalse(self.a.decidir(replace(self.s,actor="otro"))[0])
    def test_exclusion(self): self.assertEqual(self.a.decidir(replace(self.s,activo="prod-ficticia"))[1],"exclusion")
    def test_activo(self): self.assertFalse(self.a.decidir(replace(self.s,activo="portal-lab-extra"))[0])
    def test_metodo(self): self.assertFalse(self.a.decidir(replace(self.s,accion=Accion.ENTREVISTAR))[0])
    def test_fin_exclusivo(self): self.assertFalse(self.a.decidir(replace(self.s,instante=self.a.fin))[0])
    def test_previa(self): self.assertFalse(self.a.decidir(replace(self.s,instante=T0-timedelta(seconds=1)))[0])
    def test_naive(self): self.assertEqual(self.a.decidir(replace(self.s,instante=T0.replace(tzinfo=None)))[1],"hora_sin_zona")
    def test_suspendido(self): self.assertFalse(replace(self.a,suspendido=True).decidir(self.s)[0])
    def test_no_aprobado(self): self.assertFalse(replace(self.a,aprobado=False).decidir(self.s)[0])
    def test_ventana_invalida(self):
        with self.assertRaises(ValueError): replace(self.a,fin=T0)
    def test_revision(self):
        with self.assertRaises(ValueError): replace(self.a,revision=0)


class CambiosTest(unittest.TestCase):
    def setUp(self):
        self.a=ejemplo()
        self.p=proponer(self.a,self.a.permisos,self.a.excluidos)
    def test_version(self): self.assertEqual(activar(self.a,self.p,propietario=True,seguridad=True).revision,2)
    def test_no_propietario(self):
        with self.assertRaises(PermissionError): activar(self.a,self.p,propietario=False,seguridad=True)
    def test_no_seguridad(self):
        with self.assertRaises(PermissionError): activar(self.a,self.p,propietario=True,seguridad=False)
    def test_stale(self):
        with self.assertRaises(ValueError): activar(replace(self.a,revision=2),self.p,propietario=True,seguridad=True)
    def test_exclusion(self):
        with self.assertRaises(PermissionError): activar(self.a,replace(self.p,excluidos=frozenset()),propietario=True,seguridad=True)
    def test_suspendido(self):
        with self.assertRaises(PermissionError): activar(replace(self.a,suspendido=True),self.p,propietario=True,seguridad=True)


class AmenazasTest(unittest.TestCase):
    def test_demo(self): self.assertEqual(mapa()["F1"]["faltan"],["integridad"])
    def test_ok(self): self.assertEqual(mapa()["F2"]["faltan"],[])
    def test_duplicado(self):
        with self.assertRaises(ValueError): flujos([Nodo("a","1"),Nodo("a","2")],[])
    def test_extremo(self):
        with self.assertRaises(ValueError): flujos([Nodo("a","1")],[Flujo("F1","a","b","publico",frozenset())])
    def test_clase(self):
        with self.assertRaises(ValueError): flujos([Nodo("a","1")],[Flujo("F1","a","a","otra",frozenset())])
    def test_interno(self):
        self.assertEqual(flujos([Nodo("a","1")],[Flujo("F1","a","a","interno",frozenset())])["F1"]["faltan"],[])


class MatrizTest(unittest.TestCase):
    def setUp(self): self.c=[Caso("T1","C1","A1",2)]
    def test_demo(self): self.assertAlmostEqual(matriz_demo()["cobertura"],2/3)
    def test_vacia(self): self.assertIsNone(resumir([],[],"B1")["cobertura"])
    def test_stale(self): self.assertEqual(resumir(self.c,[Resultado("T1",Estado.PASA,"B0","E1")],"B1")["concluyentes"],0)
    def test_ausente(self): self.assertEqual(resumir(self.c,[],"B1")["estados"],{"pendiente":1})
    def test_indeterminado(self): self.assertEqual(resumir(self.c,[Resultado("T1",Estado.INDETERMINADO,"B1")],"B1")["concluyentes"],0)
    def test_peso(self):
        with self.assertRaises(ValueError): resumir([replace(self.c[0],peso=0)],[],"B1")
    def test_caso_duplicado(self):
        with self.assertRaises(ValueError): resumir(self.c*2,[],"B1")
    def test_resultado_duplicado(self):
        with self.assertRaises(ValueError): resumir(self.c,[Resultado("T1",Estado.PASA,"B1","E1")]*2,"B1")
    def test_ajeno(self):
        with self.assertRaises(ValueError): resumir(self.c,[Resultado("T2",Estado.PASA,"B1","E1")],"B1")
    def test_evidencia(self):
        with self.assertRaises(ValueError): resumir(self.c,[Resultado("T1",Estado.PASA,"B1")],"B1")
    def test_na_requiere_plan(self):
        with self.assertRaises(ValueError): resumir(self.c,[Resultado("T1",Estado.NO_APLICA,"B1")],"B1")
    def test_na(self): self.assertIsNone(resumir([replace(self.c[0],aplicable=False)],[],"B1")["tasa_pasa"])


class MuestreoTest(unittest.TestCase):
    def test_pequeño(self): self.assertEqual(prob_omitir(10,1,3),Fraction(7,10))
    def test_todos(self): self.assertEqual(prob_omitir(10,2,10),0)
    def test_nada(self): self.assertEqual(prob_omitir(10,2,0),1)
    def test_ningun_defecto(self): self.assertIsNone(n_minimo(10,0,Fraction(1,20)))
    def test_minimo(self):
        n=n_minimo(100,5,Fraction(1,20))
        self.assertEqual(n,45)
        self.assertLessEqual(prob_omitir(100,5,n),Fraction(1,20))
        self.assertGreater(prob_omitir(100,5,n-1),Fraction(1,20))
    def test_invalido(self):
        with self.assertRaises(ValueError): prob_omitir(10,11,1)
    def test_alfa(self):
        with self.assertRaises(ValueError): n_minimo(10,1,0)
    def test_determinista(self): self.assertEqual(muestra(list("abcd"),2),muestra(list("dcba"),2))
    def test_duplicado(self):
        with self.assertRaises(ValueError): muestra(["a","a"],1)


class OraculosTest(unittest.TestCase):
    def setUp(self): self.o=Observacion(True,True,403,2,2,True)
    def test_denegacion(self): self.assertEqual(evaluar(self.o,False,0),Estado.PASA)
    def test_lateral(self): self.assertEqual(evaluar(replace(self.o,contador_despues=3),False,0),Estado.FALLA)
    def test_http_200(self): self.assertEqual(evaluar(replace(self.o,estado_http=200),False,0),Estado.FALLA)
    def test_http_503(self): self.assertEqual(evaluar(replace(self.o,estado_http=503),False,0),Estado.INDETERMINADO)
    def test_fixture(self): self.assertEqual(evaluar(replace(self.o,identidad_fixture_ok=False),False,0),Estado.INDETERMINADO)
    def test_transporte(self): self.assertEqual(evaluar(replace(self.o,transporte_ok=False),False,0),Estado.INDETERMINADO)
    def test_evidencia(self): self.assertEqual(evaluar(replace(self.o,evidencia=False),False,0),Estado.INDETERMINADO)
    def test_contador(self): self.assertEqual(evaluar(replace(self.o,contador_antes=None),False,0),Estado.INDETERMINADO)
    def test_permiso(self): self.assertEqual(evaluar(replace(self.o,estado_http=201,contador_despues=3),True,1),Estado.PASA)
    def test_oraculo_invalido(self):
        with self.assertRaises(ValueError): evaluar(self.o,False,1)


class PresupuestoTest(unittest.TestCase):
    def setUp(self): self.g=Guardia(Limites(2,1,100,0,10))
    def res(self, t=1, **kw):
        params=dict(alcance_ok=True,latencia_ms=10,salud_ok=True);params.update(kw)
        return self.g.reservar(t,**params)
    def test_max_paralelas(self): self.assertTrue(self.res()[0]);self.assertEqual(self.res()[1],"concurrencia")
    def test_liberar(self): self.res();self.g.liberar();self.assertTrue(self.res(2)[0])
    def test_cuota(self):
        self.res();self.g.liberar();self.res(2);self.g.liberar()
        self.assertEqual(self.res(3)[1],"cuota")
    def test_latencia(self): self.assertEqual(self.res(latencia_ms=101)[1],"latencia");self.assertFalse(self.res(2)[0])
    def test_salud(self): self.assertEqual(self.res(salud_ok=False)[1],"seguridad")
    def test_alcance(self): self.assertEqual(self.res(alcance_ok=False)[1],"seguridad")
    def test_ventana(self): self.assertEqual(self.res(10)[1],"ventana")
    def test_reloj(self): self.res(2);self.g.liberar();self.assertEqual(self.res(1)[1],"reloj")
    def test_nan(self): self.assertEqual(self.res(latencia_ms=float("nan"))[1],"latencia")
    def test_liberar_sin_reserva(self):
        with self.assertRaises(ValueError): self.g.liberar()
    def test_concurrencia(self):
        with ThreadPoolExecutor(max_workers=4) as ex: resultados=list(ex.map(lambda _:self.res(),range(8)))
        self.assertEqual(sum(r[0] for r in resultados),1)


class EvidenciaTest(unittest.TestCase):
    def setUp(self): self.b=sintetizar({"caso":"T1","build":"B1","estado":"pasa"});self.m=manifiesto({"E1":self.b})
    def test_digest(self): self.assertEqual(len(sha(self.b)),64)
    def test_ok(self): self.assertTrue(verificar({"E1":self.b},self.m))
    def test_modificado(self): self.assertFalse(verificar({"E1":self.b+b"!"},self.m))
    def test_faltante(self): self.assertFalse(verificar({},self.m))
    def test_adicional(self): self.assertFalse(verificar({"E1":self.b,"E2":b"x"},self.m))
    def test_id(self):
        with self.assertRaises(ValueError): manifiesto({"../E1":b"x"})
    def test_campo(self):
        with self.assertRaises(ValueError): sintetizar({"caso":"T1","build":"B1","estado":"pasa","cuerpo":"ficticio"})
    def test_tipos(self):
        with self.assertRaises(ValueError): sintetizar({"caso":"T1","build":"B1","estado":"pasa","codigo":True})
    def test_orden(self): self.assertEqual(self.b,sintetizar({"estado":"pasa","build":"B1","caso":"T1"}))


class ConfigTest(unittest.TestCase):
    def setUp(self): self.r=[Regla("T1","debug",False)]
    def test_ok(self): self.assertEqual(revisar(self.r,{"debug":False})["T1"],Estado.PASA)
    def test_error(self): self.assertEqual(revisar(self.r,{"debug":True})["T1"],Estado.FALLA)
    def test_falta(self): self.assertEqual(revisar(self.r,{})["T1"],Estado.INDETERMINADO)
    def test_none(self): self.assertEqual(revisar(self.r,{"debug":None})["T1"],Estado.INDETERMINADO)
    def test_false_int(self): self.assertEqual(revisar(self.r,{"debug":0})["T1"],Estado.FALLA)
    def test_duplicado(self):
        with self.assertRaises(ValueError): revisar(self.r*2,{})


class TriageTest(unittest.TestCase):
    def setUp(self): self.a=Alerta("HERRA","A1","C1","CTRL","B1","E1")
    def test_grupos(self): self.assertEqual(len(agrupar([self.a,replace(self.a,herramienta="HERRB",evidencia="E2")])),1)
    def test_build(self): self.assertEqual(len(agrupar([self.a,replace(self.a,build="B2")])),2)
    def test_activo(self): self.assertEqual(len(agrupar([self.a,replace(self.a,activo="A2")])),2)
    def test_incompleto(self):
        with self.assertRaises(ValueError): agrupar([replace(self.a,evidencia="")])
    def test_base_rate(self): self.assertEqual(metricas(9,99,891,1)["precision"],Fraction(1,12))
    def test_sin_alertas(self): self.assertIsNone(metricas(0,0,10,0)["precision"])
    def test_sensibilidad(self): self.assertEqual(metricas(9,99,891,1)["sensibilidad"],Fraction(9,10))
    def test_conteo(self):
        with self.assertRaises(ValueError): metricas(0,-1,0,0)


class PrioridadTest(unittest.TestCase):
    def setUp(self): self.hoy=date(2026,12,20);self.c=Contexto(True,False,"interna",1,True)
    def test_p2(self): self.assertEqual(priorizar(self.c,self.hoy)[0],"P2")
    def test_p1(self): self.assertEqual(priorizar(replace(self.c,impacto=3),self.hoy)[0],"P1")
    def test_p0(self): self.assertEqual(priorizar(replace(self.c,kev=True),self.hoy)[0],"P0")
    def test_candidato(self): self.assertEqual(priorizar(replace(self.c,confirmado=False,kev=True),self.hoy)[0],"VALIDAR_URGENTE")
    def test_desconocida(self): self.assertEqual(priorizar(replace(self.c,exposicion="desconocida"),self.hoy)[0],"P1")
    def test_epss_vencido(self): self.assertEqual(priorizar(replace(self.c,epss=.8,fecha_epss=self.hoy-timedelta(days=8)),self.hoy)[0],"P2")
    def test_epss_vigente(self): self.assertEqual(priorizar(replace(self.c,epss=.8,fecha_epss=self.hoy),self.hoy)[0],"P1")
    def test_epss_sin_fecha(self):
        with self.assertRaises(ValueError): priorizar(replace(self.c,epss=.2),self.hoy)
    def test_cvss_fuera(self):
        with self.assertRaises(ValueError): priorizar(replace(self.c,cvss=11),self.hoy)
    def test_cvss_no_domina(self): self.assertEqual(priorizar(replace(self.c,cvss=9.8),self.hoy)[0],"P2")


class FlujoTest(unittest.TestCase):
    def setUp(self):
        self.h=confirmar(Hallazgo("H1","B1"),"E1")
        self.d=declarar(self.h,"B2","dev-a")
    def rt(self, **kw):
        p=dict(build="B2",evaluador="eval-b",evidencia="E2",mismo_control=True,base_pasa=True,denegacion_pasa=True)
        p.update(kw);return retest(self.d,**p)
    def test_cierre(self): self.assertEqual(self.rt().fase,Fase.CERRADO)
    def test_reabre(self): self.assertEqual(self.rt(denegacion_pasa=False).fase,Fase.REABIERTO)
    def test_base(self): self.assertEqual(self.rt(base_pasa=False).fase,Fase.REABIERTO)
    def test_inconcluso(self): self.assertEqual(self.rt(base_pasa=None),self.d)
    def test_otro_control(self): self.assertEqual(self.rt(mismo_control=False),self.d)
    def test_evaluador(self):
        with self.assertRaises(PermissionError): self.rt(evaluador="dev-a")
    def test_build(self):
        with self.assertRaises(ValueError): self.rt(build="B1")
    def test_evidencia(self):
        with self.assertRaises(ValueError): self.rt(evidencia="")
    def test_declarar_mismo(self):
        with self.assertRaises(ValueError): declarar(self.h,"B1","dev-a")


class DBTest(unittest.TestCase):
    def test_demo(self): self.assertEqual(db_demo(),("pasa","pasa",True,True))
    def test_rowcount(self):
        db=crear()
        try:
            self.assertEqual(editar(db,"LAB-A","D1","aula"),1)
        finally: db.close()
    def test_otro_tenant(self):
        db=crear()
        try:
            antes=vista(db)
            self.assertEqual(editar(db,"LAB-A","D2","aula"),0)
            self.assertEqual(antes,vista(db))
        finally: db.close()
    def test_clave_compuesta(self):
        db=crear()
        try:
            editar(db,"LAB-A","D1","aula")
            self.assertEqual(vista(db)[1],("LAB-B","D1","ficticio-b"))
        finally: db.close()


class HTTPTest(unittest.TestCase):
    def test_antes(self): self.assertEqual(http(corregido=False),[("T1","pasa",200),("T2","falla",200),("T3","falla",403)])
    def test_despues(self): self.assertEqual(http(),[("T1","pasa",200),("T2","pasa",200),("T3","pasa",403)])


class MetricasTest(unittest.TestCase):
    def test_wilson(self): self.assertAlmostEqual(wilson(0,30)[1],.113513393)
    def test_vacia(self): self.assertIsNone(wilson(0,0))
    def test_invalida(self):
        with self.assertRaises(ValueError): wilson(5,3)
    def test_cerrado_futuro(self):
        x=Ticket("A",T0,T0+timedelta(hours=1),T0+timedelta(hours=3))
        self.assertEqual(resumen([x],T0+timedelta(hours=2))["abiertos_vencidos"],1)
    def test_igual(self):
        x=Ticket("A",T0,T0,T0)
        self.assertEqual(resumen([x],T0)["cumplimiento_cerrados"],1)
    def test_sin_cerrados(self): self.assertIsNone(resumen([],T0)["cumplimiento_cerrados"])
    def test_futuro(self):
        x=Ticket("A",T0+timedelta(hours=1),T0+timedelta(hours=2))
        self.assertEqual(resumen([x],T0)["abiertos"],0)


class ReporteTest(unittest.TestCase):
    def setUp(self): self.f=Fila("H1","T1","B1",Estado.FALLA,"E1","P1")
    def test_json_csv(self):
        a,b=exportar([self.f]);self.assertEqual(json.loads(a),list(csv.DictReader(io.StringIO(b))))
    def test_formulas(self):
        with self.assertRaises(ValueError): exportar([replace(self.f,id="=1+1")])
    def test_duplicado(self):
        with self.assertRaises(ValueError): exportar([self.f,self.f])
    def test_orden(self):
        f2=replace(self.f,id="H2")
        self.assertEqual(exportar([f2,self.f]),exportar([self.f,f2]))


class IntegradorTest(unittest.TestCase):
    def test_resultado(self):
        r=ejecutar();self.assertEqual(r["antes"]["tasa_pasa"],.5);self.assertEqual(r["despues"]["tasa_pasa"],1)
    def test_cierre(self): self.assertEqual(ejecutar()["cierre"],"cerrado")
    def test_evidencia(self): self.assertEqual(ejecutar()["objetos"],4)
    def test_determinismo(self): self.assertEqual(ejecutar(),ejecutar())


if __name__ == "__main__":
    unittest.main()
