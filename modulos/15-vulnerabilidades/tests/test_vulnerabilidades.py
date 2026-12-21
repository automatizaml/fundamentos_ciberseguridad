import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
from dataclasses import replace
from datetime import timedelta
from decimal import Decimal as D
import limites as l, autorizacion as a, registros as r, versiones as v, debian as db, aplicabilidad as ap, vex as vx, cvss31 as c3, cvss40 as c4, epss as e, senales as s, prioridad as p, remediacion as re, metricas as m, sbom as sb, triage as tr, integrador as it

class LimitesTest(unittest.TestCase):
    def test_valid(self):self.assertEqual(l.decodificar(b"\x00\x01A"),b"A")
    def test_vacio(self):self.assertEqual(l.decodificar(b"\x00\x00"),b"")
    def test_corto(self):
        with self.assertRaises(ValueError):l.decodificar(b"\x00")
    def test_incompleto(self):
        with self.assertRaises(ValueError):l.decodificar(b"\x00\x02A")
    def test_excedente(self):
        with self.assertRaises(ValueError):l.decodificar(b"\x00\x00A")
    def test_negativos(self):self.assertFalse(l.longitud_valida(5,-1,2))
    def test_tope(self):self.assertTrue(l.longitud_valida(34,2,32))
    def test_exceso(self):self.assertFalse(l.longitud_valida(35,2,33))
    def test_tipo(self):
        with self.assertRaises(TypeError):l.longitud_valida(5,True,1)
class AutorizacionTest(unittest.TestCase):
    def setUp(self):self.c=a.Contexto("U1","T1",frozenset({"lector_propio"}));self.r=a.Registro("D1","T1","U1")
    def test_propio(self):self.assertTrue(a.permite(self.c,self.r))
    def test_otro_dueno(self):self.assertFalse(a.permite(self.c,replace(self.r,propietario="U2")))
    def test_otro_tenant(self):self.assertFalse(a.permite(self.c,replace(self.r,tenant="T2")))
    def test_equipo(self):self.assertTrue(a.permite(replace(self.c,roles=frozenset({"lector_equipo"})),replace(self.r,propietario="U2")))
    def test_equipo_otro_tenant(self):self.assertFalse(a.permite(replace(self.c,roles=frozenset({"lector_equipo"})),replace(self.r,tenant="T2")))
    def test_sin_rol(self):self.assertFalse(a.permite(replace(self.c,roles=frozenset()),self.r))
    def test_usuario_vacio(self):self.assertFalse(a.permite(replace(self.c,usuario=""),self.r))
class RegistrosTest(unittest.TestCase):
    def setUp(self):self.f=r.Ficha("LAB-0001","publicado","A",r.T0,("CWE-125",))
    def test_publicado(self):self.assertEqual(r.reconciliar([self.f],r.T0)[self.f.id][0],"publicado")
    def test_conflicto(self):self.assertEqual(r.reconciliar([self.f,replace(self.f,estado="rechazado",fuente="B")],r.T0)[self.f.id][0],"conflicto")
    def test_revision(self):self.assertEqual(r.reconciliar([self.f,replace(self.f,estado="rechazado",modificado=r.T0+timedelta(hours=1))],r.T0+timedelta(hours=1))[self.f.id][0],"rechazado")
    def test_no_cve_real(self):
        with self.assertRaises(ValueError):r.validar(replace(self.f,id="CVE-2026-1234"))
    def test_fecha_futura(self):
        with self.assertRaises(ValueError):r.reconciliar([self.f],r.T0-timedelta(seconds=1))
    def test_cwe_formato(self):
        with self.assertRaises(ValueError):r.validar(replace(self.f,cwe=("otro",)))
class VersionesTest(unittest.TestCase):
    def test_numerico(self):self.assertEqual(v.cmp("1.9.0","1.10.0"),-1)
    def test_rc(self):self.assertEqual(v.cmp("1.2.0-rc.1","1.2.0"),-1)
    def test_pre_numerico(self):self.assertEqual(v.cmp("1.2.0-rc.9","1.2.0-rc.10"),-1)
    def test_pre_tipo(self):self.assertEqual(v.cmp("1.2.0-1","1.2.0-a"),-1)
    def test_pre_longitud(self):self.assertEqual(v.cmp("1.2.0-a","1.2.0-a.b"),-1)
    def test_build(self):self.assertEqual(v.cmp("1.2.0+x","1.2.0+y"),0)
    def test_inicio(self):self.assertTrue(v.en_rango("1.0.0","1.0.0","1.2.0"))
    def test_fin(self):self.assertFalse(v.en_rango("1.2.0","1.0.0","1.2.0"))
    def test_cero(self):
        with self.assertRaises(ValueError):v.parse("01.0.0")
    def test_cero_pre(self):
        with self.assertRaises(ValueError):v.parse("1.0.0-a.01")
    def test_deb_no(self):
        with self.assertRaises(ValueError):v.parse("1:1.2-1")
    def test_rango_invertido(self):
        with self.assertRaises(ValueError):v.en_rango("1.0.0","2.0.0","1.0.0")
class DebianTest(unittest.TestCase):
    @unittest.skipUnless(db.shutil.which("dpkg"),"dpkg no disponible")
    def test_revision(self):self.assertEqual(db.comparar(0),-1)
    @unittest.skipUnless(db.shutil.which("dpkg"),"dpkg no disponible")
    def test_prerelease(self):self.assertEqual(db.comparar(1),-1)
    @unittest.skipUnless(db.shutil.which("dpkg"),"dpkg no disponible")
    def test_epoch(self):self.assertEqual(db.comparar(2),1)
    @unittest.skipUnless(db.shutil.which("dpkg"),"dpkg no disponible")
    def test_igual(self):self.assertEqual(db.comparar(3),0)
    @unittest.skipUnless(db.shutil.which("dpkg"),"dpkg no disponible")
    def test_ubuntu(self):self.assertEqual(db.comparar(4),-1)
    @unittest.skipUnless(db.shutil.which("dpkg"),"dpkg no disponible")
    def test_debian(self):self.assertEqual(db.comparar(5),-1)
    def test_indice(self):
        with self.assertRaises(ValueError):db.comparar(-1)
class AplicabilidadTest(unittest.TestCase):
    def setUp(self):self.c,self.a=ap.ejemplo()
    def test_falta_config(self):self.assertEqual(ap.evaluar(self.c,self.a),"indeterminado")
    def test_ausente(self):self.assertEqual(ap.evaluar(self.c,self.a,False),"condicion_ausente_observada")
    def test_presente(self):self.assertEqual(ap.evaluar(self.c,self.a,True),"aplicable_segun_modelo")
    def test_otro_producto(self):self.assertEqual(ap.evaluar(replace(self.c,producto="otro"),self.a),"identidad_no_coincide")
    def test_sin_build(self):self.assertEqual(ap.evaluar(replace(self.c,build=None),self.a),"indeterminado")
    def test_fuera(self):self.assertEqual(ap.evaluar(replace(self.c,version="1.3.0"),self.a),"fuera_rango_declarado")
    def test_incompleto(self):self.assertEqual(ap.evaluar(replace(self.c,version="1.3.0"),replace(self.a,completo=False)),"indeterminado")
    def test_version_invalida(self):self.assertEqual(ap.evaluar(replace(self.c,version="1.2-1"),self.a),"indeterminado")
class VexTest(unittest.TestCase):
    def setUp(self):self.v=vx.ejemplo()
    def q(self,x=None,build="B1",corte=vx.T0,emisores=None):return vx.revisar(x or self.v,"LAB-0001",build,corte,timedelta(days=7),{"proveedor-lab"} if emisores is None else emisores)
    def test_ok(self):self.assertEqual(self.q(),"no_afectado")
    def test_build(self):self.assertEqual(self.q(build="B2"),"no_aplica_a_identidad")
    def test_sin_justificacion(self):self.assertEqual(self.q(replace(self.v,justificacion="")),"indeterminado")
    def test_vencido(self):self.assertEqual(self.q(corte=vx.T0+timedelta(days=8)),"indeterminado")
    def test_frontera(self):self.assertEqual(self.q(corte=vx.T0+timedelta(days=7)),"no_afectado")
    def test_emisor(self):self.assertEqual(self.q(emisores=set()),"indeterminado")
    def test_investigando(self):self.assertEqual(self.q(replace(self.v,estado="investigando")),"investigando")
class CVSS31Test(unittest.TestCase):
    def test_98(self):self.assertEqual(c3.trace(c3.V)["base"],D("9.8"))
    def test_75(self):self.assertEqual(c3.trace(c3.V.replace("I:H/A:H","I:N/A:N"))["base"],D("7.5"))
    def test_100(self):self.assertEqual(c3.trace(c3.V.replace("S:U","S:C"))["base"],D("10"))
    def test_43(self):self.assertEqual(c3.trace("CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:N/A:N")["base"],D("4.3"))
    def test_sin_impacto(self):self.assertEqual(c3.trace(c3.V.replace("C:H/I:H/A:H","C:N/I:N/A:N"))["base"],0)
    def test_temporal(self):self.assertEqual(c3.trace(c3.V+"/E:F/RL:O/RC:C")["temporal"],D("9.1"))
    def test_ambiental(self):self.assertEqual(c3.trace(c3.V+"/E:F/RL:O/RC:C/CR:H/MAV:L")["ambiental"],D("7.8"))
    def test_ambiental_no_impacto(self):self.assertEqual(c3.trace(c3.V+"/MC:N/MI:N/MA:N")["ambiental"],0)
    def test_mod_scope(self):self.assertGreater(c3.trace(c3.V+"/MS:C")["ambiental"],0)
    def test_redondeo(self):self.assertEqual(c3.roundup(D("4.02")),D("4.1"))
    def test_redondeo_exacto(self):self.assertEqual(c3.roundup(D("4.0")),D("4"))
    def test_severidad(self):self.assertEqual(c3.severidad(D("9.0")),"critica")
    def test_duplicada(self):
        with self.assertRaises(ValueError):c3.parse(c3.V+"/AV:N")
    def test_falta(self):
        with self.assertRaises(ValueError):c3.parse(c3.V.rsplit("/",1)[0])
    def test_invalida(self):
        with self.assertRaises(ValueError):c3.parse(c3.V.replace("AV:N","AV:NN"))
    def test_referencia_6_4(self):self.assertEqual(c3.trace("CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:L/I:L/A:N")["base"],D("6.4"))
    def test_referencia_3_1(self):self.assertEqual(c3.trace("CVSS:3.1/AV:N/AC:H/PR:N/UI:R/S:U/C:L/I:N/A:N")["base"],D("3.1"))
    def test_espacio_base(self):
        from itertools import product
        n=0
        for vals in product(*c3.BASE.values()):
            vec="CVSS:3.1/"+"/".join(k+":"+v for k,v in zip(c3.BASE,vals))
            x=c3.trace(vec)["base"];self.assertTrue(0<=x<=10);self.assertEqual(x*10,(x*10).to_integral_value());n+=1
        self.assertEqual(n,2592)
    def test_orden_libre(self):self.assertEqual(c3.trace("CVSS:3.1/"+"/".join(reversed(c3.V.split("/")[1:])))["base"],D("9.8"))
class CVSS40Test(unittest.TestCase):
    def test_base(self):self.assertEqual(c4.analizar(c4.V)["tipo"],"CVSS-B")
    def test_bt(self):self.assertEqual(c4.analizar(c4.V+"/E:P")["tipo"],"CVSS-BT")
    def test_be(self):self.assertEqual(c4.analizar(c4.V+"/CR:M")["tipo"],"CVSS-BE")
    def test_bte(self):self.assertEqual(c4.analizar(c4.V+"/E:P/CR:M")["tipo"],"CVSS-BTE")
    def test_defecto(self):self.assertEqual(c4.efectivo(c4.parse(c4.V))["E"],"A")
    def test_macro(self):self.assertEqual(c4.analizar(c4.V+"/E:P/CR:M")["macro"],"001211")
    def test_safety(self):self.assertEqual(c4.analizar(c4.V+"/MSI:S")["macro"][3],"0")
    def test_suplemental(self):self.assertEqual(c4.analizar(c4.V+"/S:P/AU:Y/U:Red")["tipo"],"CVSS-B")
    def test_sin_score(self):self.assertIsNone(c4.analizar(c4.V)["score"])
    def test_sin_impacto(self):self.assertTrue(c4.analizar(c4.V.replace("VC:H/VI:L","VC:N/VI:N"))["sin_impactos"])
    def test_orden(self):
        with self.assertRaises(ValueError):c4.parse(c4.V+"/CR:H/E:A")
    def test_dup(self):
        with self.assertRaises(ValueError):c4.parse(c4.V+"/E:A/E:P")
    def test_scope_no(self):
        with self.assertRaises(ValueError):c4.parse(c4.V+"/S:U")
    def test_invalid(self):
        with self.assertRaises(ValueError):c4.parse(c4.V.replace("AT:N","AT:H"))
class EPSSTest(unittest.TestCase):
    def setUp(self):self.rows=e.ejemplo()
    def test_tp(self):self.assertEqual(e.evaluar(self.rows,D(".4"))["tp"],2)
    def test_fp(self):self.assertEqual(e.evaluar(self.rows,D(".4"))["fp"],1)
    def test_fn(self):self.assertEqual(e.evaluar(self.rows,D(".4"))["fn"],1)
    def test_tn(self):self.assertEqual(e.evaluar(self.rows,D(".4"))["tn"],4)
    def test_effort(self):self.assertEqual(e.evaluar(self.rows,D(".4"))["esfuerzo"],D(".375"))
    def test_brier(self):self.assertEqual(e.evaluar(self.rows,D(".4"))["brier"],D(".214125"))
    def test_esperado(self):self.assertEqual(e.evaluar(self.rows,D(".4"))["esperados"],D("2.18"))
    def test_vacio(self):self.assertIsNone(e.evaluar([],D(".4"))["precision"])
    def test_intervalos(self):self.assertEqual(sum(x[2] for x in e.calibracion(self.rows,[D(0),D(".5"),D(1)])),8)
    def test_limite_uno(self):self.assertEqual(e.calibracion([e.Fila("A",D(1),1)],[D(0),D(".5"),D(1)])[1][2],1)
    def test_nan(self):
        with self.assertRaises(ValueError):e.evaluar([e.Fila("A",D("NaN"),1)],D(".4"))
    def test_dup(self):
        with self.assertRaises(ValueError):e.evaluar(self.rows+self.rows,D(".4"))
class SenalesTest(unittest.TestCase):
    def setUp(self):self.e,self.k=s.ejemplo()
    def q(self,x=None,k=None,id="LAB-0001",corte=s.T0):return s.evaluar(id,x or self.e,k or self.k,corte,timedelta(days=2))
    def test_prob(self):self.assertEqual(self.q()["epss"],D(".08"))
    def test_percentil(self):self.assertEqual(self.q()["percentil"],D(".94"))
    def test_kev(self):self.assertTrue(self.q()["kev"])
    def test_ausente(self):self.assertFalse(self.q(id="LAB-0002")["kev"])
    def test_incompleto(self):self.assertIsNone(self.q(k=replace(self.k,completo=False),id="LAB-0002")["kev"])
    def test_vencido(self):self.assertIsNone(self.q(corte=s.T0+timedelta(days=3))["epss"])
    def test_vencido_kev(self):self.assertIsNone(self.q(corte=s.T0+timedelta(days=3))["kev"])
    def test_futuro(self):
        with self.assertRaises(ValueError):self.q(corte=s.T0-timedelta(seconds=1))
class PrioridadTest(unittest.TestCase):
    def setUp(self):self.c=p.ejemplo()
    def test_kev(self):self.assertEqual(p.decidir(self.c[0]),"P1")
    def test_impacto(self):self.assertEqual(p.decidir(self.c[1]),"P1")
    def test_indeterminado(self):self.assertEqual(p.decidir(self.c[2]),"VALIDAR")
    def test_p3(self):self.assertEqual(p.decidir(self.c[3]),"P3")
    def test_kev_desconocido(self):self.assertEqual(p.decidir(replace(self.c[3],kev=None)),"P2")
    def test_epss_desconocido(self):self.assertEqual(p.decidir(replace(self.c[3],epss=None)),"P2")
    def test_evidencia(self):self.assertEqual(p.decidir(replace(self.c[1],evidencia="")),"VALIDAR")
    def test_no_afectado(self):self.assertEqual(p.decidir(replace(self.c[1],aplicabilidad="no_afectado")),"REVISAR_CIERRE")
    def test_sin_control(self):self.assertEqual(p.decidir(replace(self.c[3],control_verificado=False)),"P2")
class RemediacionTest(unittest.TestCase):
    def setUp(self):self.c,self.r=re.ejemplo()
    def test_ok(self):self.assertEqual(re.cerrar(self.c,self.r,re.T0),"cierre_propuesto")
    def test_autorizacion(self):self.assertEqual(re.cerrar(replace(self.c,autorizado=False),self.r,re.T0),"cambio_no_verificado")
    def test_build(self):self.assertEqual(re.cerrar(self.c,replace(self.r,build="B1"),re.T0),"retest_no_comparable")
    def test_rollback(self):self.assertEqual(re.cerrar(replace(self.c,rollback_documentado=False),self.r,re.T0),"cambio_no_verificado")
    def test_runtime(self):self.assertEqual(re.cerrar(self.c,replace(self.r,runtime_verificado=False),re.T0),"pendiente")
    def test_regresion(self):self.assertEqual(re.cerrar(self.c,replace(self.r,regresion=False),re.T0),"pendiente")
    def test_alcance(self):self.assertEqual(re.cerrar(self.c,replace(self.r,alcance_igual=False),re.T0),"retest_no_comparable")
class MetricasTest(unittest.TestCase):
    def test_universo(self):self.assertEqual(m.demo()["universo"],4)
    def test_vencidos(self):self.assertEqual(m.demo()["vencidos"],2)
    def test_sin_ficha(self):self.assertEqual(m.demo()["sin_ficha"],1)
    def test_excepcion(self):self.assertEqual(m.demo()["excepcion_vigente"],1)
    def test_cerrados(self):self.assertEqual(m.demo()["cerrados"],1)
    def test_vacio(self):self.assertIsNone(m.resumen([],[],m.T0)["cumplimiento_cerrados"])
    def test_dup(self):
        with self.assertRaises(ValueError):m.resumen(["L1","L1"],[],m.T0)
    def test_falta_evidencia(self):self.assertEqual(m.demo()["abiertos"],2)
class SBOMTest(unittest.TestCase):
    def setUp(self):self.a,self.b=sb.ejemplo()
    def test_version(self):self.assertEqual(sb.comparar(self.a,self.b)["version_distinta"],("lib-a",))
    def test_digest(self):self.assertEqual(sb.comparar(self.a,self.b)["digests_distintos"],("lib-a",))
    def test_incompleto(self):self.assertIsNone(sb.comparar(self.a,self.b)["ausente_runtime"])
    def test_completo(self):self.assertEqual(sb.comparar(self.a,replace(self.b,completa=True))["ausente_runtime"],("lib-b",))
    def test_distinto_build(self):self.assertEqual(sb.comparar(self.a,replace(self.b,build="B2"))["estado"],"no_comparable")
    def test_sin_metadato(self):self.assertEqual(sb.comparar(self.a,replace(self.b,componentes=(replace(self.b.componentes[0],digest=None),)))["sin_metadato"],("lib-a",))
class TriageTest(unittest.TestCase):
    def setUp(self):self.a=tr.ejemplo()
    def test_conflicto(self):self.assertEqual(next(iter(tr.agrupar(self.a).values()))["estado"],"conflicto")
    def test_dup(self):self.assertEqual(len(next(iter(tr.agrupar(self.a).values()))["observaciones"]),3)
    def test_build(self):self.assertEqual(len(tr.agrupar(self.a+[replace(self.a[0],build="B2")])),2)
    def test_candidato(self):self.assertEqual(next(iter(tr.agrupar(self.a[:1]).values()))["estado"],"indeterminado")
    def test_afectado(self):self.assertEqual(next(iter(tr.agrupar(self.a[:3]).values()))["estado"],"afectado")
class IntegracionTest(unittest.TestCase):
    def test_total(self):self.assertEqual(it.ejecutar()["total"],4)
    def test_falta_score(self):self.assertEqual(it.ejecutar()["sin_score"],1)
    def test_urgente(self):self.assertEqual(it.ejecutar()["decisiones"]["P1"],2)
    def test_reproducibilidad(self):self.assertEqual(it.ejecutar(),it.ejecutar())
    def test_severidad_no_prioridad(self):self.assertEqual(it.ejecutar()["filas"][0]["decision"],"P1");self.assertEqual(it.ejecutar()["filas"][0]["severidad"],"media")
if __name__=="__main__":unittest.main()
