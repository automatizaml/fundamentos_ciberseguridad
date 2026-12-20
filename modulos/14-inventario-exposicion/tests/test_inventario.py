import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
import unittest
from dataclasses import replace
from datetime import timedelta
import identidad as i, observaciones as o, direcciones as d, socket_local as sl
import servicios as sv, dns_fixture as dns, publicaciones as p, capas as ca, cloud as cl
import proxy as px, certificados as ct, software as sw, identidades as ii, dependencias as dp
import deriva as dr, metricas as me, integrador as it
from observaciones import T0


class IdentidadTest(unittest.TestCase):
    def setUp(self): self.a=i.ejemplo()
    def test_distintos(self): self.assertEqual(len(i.indexar(self.a)),2)
    def test_colision(self): self.assertEqual(len(i.colisiones(self.a)),1)
    def test_ip_mutable(self): self.assertEqual(replace(self.a[0],ip="192.0.2.20").clave,self.a[0].clave)
    def test_cuenta(self): self.assertNotEqual(self.a[0].clave,self.a[1].clave)
    def test_ambiente(self): self.assertFalse(i.colisiones([self.a[0],replace(self.a[1],ambiente="pre")]))
    def test_retirado(self): self.assertFalse(i.colisiones([self.a[0],replace(self.a[1],ciclo="retirado")]))
    def test_dup(self):
        with self.assertRaises(ValueError):i.indexar(self.a+[self.a[0]])
    def test_clave(self):
        with self.assertRaises(ValueError):i.Clave("","A","R","VM")
    def test_ciclo_invalido(self):
        with self.assertRaises(ValueError):i.indexar([replace(self.a[0],ciclo="otra")])


class ObservacionesTest(unittest.TestCase):
    def setUp(self):self.rows=o.ejemplo()
    def r(self,filas=None,tiempo=T0):
        return o.reconciliar(self.rows if filas is None else filas,"VM1","build",tiempo,timedelta(hours=1))
    def test_conflicto(self): self.assertEqual(self.r()[0],o.Estado.CONFLICTO)
    def test_referencias(self): self.assertEqual(self.r()[2],("E1","E2"))
    def test_una(self): self.assertEqual(self.r(self.rows[:1])[:2],(o.Estado.CONOCIDO,"B1"))
    def test_vencido(self): self.assertEqual(self.r(tiempo=T0+timedelta(hours=2))[0],o.Estado.VENCIDO)
    def test_frontera(self): self.assertEqual(self.r(tiempo=T0+timedelta(hours=1))[0],o.Estado.CONFLICTO)
    def test_desconocido(self): self.assertEqual(self.r([])[0],o.Estado.DESCONOCIDO)
    def test_misma_fuente_ultima(self):
        f=replace(self.rows[0],valor="B0",hora=T0-timedelta(minutes=1))
        self.assertEqual(self.r([f,self.rows[0]])[1],"B1")
    def test_simultaneas(self):
        f=replace(self.rows[0],valor="B0")
        self.assertEqual(self.r([f,self.rows[0]])[0],o.Estado.CONFLICTO)
    def test_futura(self):
        with self.assertRaises(ValueError):self.r([replace(self.rows[0],hora=T0+timedelta(seconds=1))])
    def test_zona(self):
        with self.assertRaises(ValueError):self.r([replace(self.rows[0],hora=T0.replace(tzinfo=None))])
    def test_consenso(self):self.assertEqual(self.r([self.rows[0],replace(self.rows[1],valor="B1")])[1],"B1")


class DireccionesTest(unittest.TestCase):
    def setUp(self): self.b=d.Bind("N1","127.0.0.1",8080,"tcp")
    def test_loopback(self):self.assertEqual(d.clase("127.0.0.1"),"loopback")
    def test_ipv6_loopback(self):self.assertEqual(d.clase("::1"),"loopback")
    def test_doc4(self):self.assertEqual(d.clase("198.51.100.3"),"documentacion")
    def test_doc6(self):self.assertEqual(d.clase("2001:db8::3"),"documentacion")
    def test_privada(self):self.assertEqual(d.clase("172.16.0.1"),"rfc1918")
    def test_cgn(self):self.assertEqual(d.clase("100.64.0.1"),"compartida_cgn")
    def test_ula(self):self.assertEqual(d.clase("fd00::1"),"ula")
    def test_enlace(self):self.assertEqual(d.clase("fe80::1"),"enlace_local")
    def test_no_destino(self):self.assertEqual(d.clase("0.0.0.0"),"no_es_destino")
    def test_exacto(self):self.assertEqual(d.admite(self.b,"N1","127.0.0.1",8080,"tcp"),d.Decision.SI)
    def test_otra_interfaz(self):self.assertEqual(d.admite(self.b,"N1","192.0.2.10",8080,"tcp"),d.Decision.NO)
    def test_namespace(self):self.assertEqual(d.admite(self.b,"N2","127.0.0.1",8080,"tcp"),d.Decision.NO)
    def test_protocolo(self):self.assertEqual(d.admite(self.b,"N1","127.0.0.1",8080,"udp"),d.Decision.NO)
    def test_wildcard(self):self.assertEqual(d.admite(replace(self.b,direccion="0.0.0.0"),"N1","192.0.2.10",8080,"tcp"),d.Decision.SI)
    def test_v6only(self):self.assertEqual(d.admite(d.Bind("N1","::",8080,"tcp",True),"N1","192.0.2.10",8080,"tcp"),d.Decision.NO)
    def test_dual(self):self.assertEqual(d.admite(d.Bind("N1","::",8080,"tcp",False),"N1","192.0.2.10",8080,"tcp"),d.Decision.SI)
    def test_v6_duda(self):self.assertEqual(d.admite(d.Bind("N1","::",8080,"tcp"),"N1","192.0.2.10",8080,"tcp"),d.Decision.INDETERMINADO)
    def test_link_scope(self):self.assertEqual(d.admite(d.Bind("N1","::",8080,"tcp",True),"N1","fe80::1",8080,"tcp"),d.Decision.INDETERMINADO)
    def test_v4_mapped(self):self.assertEqual(d.admite(d.Bind("N1","::",8080,"tcp",False),"N1","::ffff:192.0.2.1",8080,"tcp"),d.Decision.INDETERMINADO)


class SocketTest(unittest.TestCase):
    def test_reales(self):
        r=sl.ejecutar()
        self.assertTrue(r["tcp"]["loopback"] and r["tcp"]["coincide"] and r["tcp"]["acepta"])
        self.assertTrue(r["udp"]["loopback"] and r["udp"]["coincide"])
        self.assertFalse(r["udp"]["acepta"])
        self.assertEqual(r["tcp"]["estado_kernel"],"0A")
        if r["tcp"]["ss_coincide"] is not None:self.assertTrue(r["tcp"]["ss_coincide"])
        if r["udp"]["ss_coincide"] is not None:self.assertTrue(r["udp"]["ss_coincide"])
    def test_filtra(self):
        addr="0100007F" if sys.byteorder=="little" else "7F000001"
        t=f"header\n 0: INVALIDO 0 0A 0 0 0 0 0 99\n 1: {addr}:1F90 0 0A 0 0 0 0 0 42"
        self.assertEqual(sl.fila_propia(t,42),("127.0.0.1",8080,"0A"))
    def test_ausente(self):
        with self.assertRaises(ValueError):sl.fila_propia("header\n",42)
    def test_duplicado(self):
        row=" 1: 0100007F:1F90 0 0A 0 0 0 0 0 42"
        with self.assertRaises(ValueError):sl.fila_propia("header\n"+row+"\n"+row,42)
    def test_malformado(self):
        with self.assertRaises(ValueError):sl.fila_propia("header\n 1: 1:1 0 0A 0 0 0 0 0 42",42)


class ServiciosTest(unittest.TestCase):
    def test_activo(self):self.assertEqual(sv.interpretar(sv.Servicio("A",True,False,True,False,True)),"escucha_observada")
    def test_socket(self):self.assertEqual(sv.interpretar(sv.Servicio("A",True,True,False,True,False)),"activacion_posible_revisar")
    def test_sin_listener(self):self.assertEqual(sv.interpretar(sv.Servicio("A",True,True,True,False,False)),"activo_sin_escucha_observada")
    def test_indeterminado(self):self.assertEqual(sv.interpretar(sv.Servicio("A",True,True,None,None,None)),"indeterminado")
    def test_snapshot(self):self.assertEqual(sv.interpretar(sv.Servicio("A",True,False,False,False,False)),"sin_escucha_observada_en_snapshot")


class DNSTest(unittest.TestCase):
    def setUp(self):self.r=dns.ejemplo()
    def test_a(self):self.assertEqual(dns.resolver(self.r,"portal.lab.test",20),("conocido",("192.0.2.10",)))
    def test_aaaa(self):self.assertEqual(dns.resolver(self.r,"portal.lab.test",20,"AAAA")[1],("2001:db8::10",))
    def test_expiracion(self):self.assertEqual(dns.resolver(self.r,"portal.lab.test",60)[0],"vencido")
    def test_expiracion6(self):self.assertEqual(dns.resolver(self.r,"portal.lab.test",30,"AAAA")[0],"vencido_familia")
    def test_sin_dato(self):self.assertEqual(dns.resolver(self.r,"otro.lab.test",20)[0],"sin_dato")
    def test_conflicto(self):
        r=self.r+[dns.Registro("portal.lab.test","A","192.0.2.20",60,0)]
        self.assertEqual(dns.resolver(r,"portal.lab.test",20)[0],"conflicto")
    def test_ciclo(self):
        r=[dns.Registro("a.lab.test","CNAME","b.lab.test",60,0),dns.Registro("b.lab.test","CNAME","a.lab.test",60,0)]
        self.assertEqual(dns.resolver(r,"a.lab.test",1)[0],"ciclo")
    def test_familia(self):
        with self.assertRaises(ValueError):dns.resolver([dns.Registro("a.lab.test","AAAA","192.0.2.1",60,0)],"a.lab.test",1)
    def test_nombres_externos(self):
        with self.assertRaises(ValueError):dns.normalizar("example.com")
    def test_normalizacion(self):self.assertEqual(dns.normalizar("PORTAL.LAB.TEST."),"portal.lab.test.")
    def test_futuro(self):
        with self.assertRaises(ValueError):dns.resolver([replace(self.r[0],tomado=21)],"portal.lab.test",20)


class PublicacionesTest(unittest.TestCase):
    def setUp(self):self.a=p.Publicacion("H1","api","tcp","127.0.0.1",8080,8000)
    def test_loopback(self):self.assertEqual(p.clasificar(self.a),"intencion_loopback")
    def test_wildcard(self):self.assertEqual(p.clasificar(replace(self.a,ip_host="0.0.0.0")),"intencion_todas_interfaces")
    def test_especifica(self):self.assertEqual(p.clasificar(replace(self.a,ip_host="192.0.2.10")),"intencion_interfaz_especifica")
    def test_default(self):self.assertEqual(p.clasificar(replace(self.a,ip_host=None)),"bind_default_indeterminado")
    def test_host_port(self):self.assertEqual(p.clasificar(replace(self.a,puerto_host=None)),"publicacion_no_confirmada")
    def test_modo(self):self.assertEqual(p.clasificar(replace(self.a,modo="routed")),"modo_fuera_del_modelo")
    def test_solape(self):self.assertEqual(p.solapamiento(self.a,replace(self.a,ip_host="0.0.0.0",servicio="proxy")),"posible")
    def test_ip_disjuntas(self):self.assertEqual(p.solapamiento(self.a,replace(self.a,ip_host="192.0.2.10")),"no")
    def test_tcp_udp(self):self.assertEqual(p.solapamiento(self.a,replace(self.a,protocolo="udp")),"no")
    def test_host_distinto(self):self.assertEqual(p.solapamiento(self.a,replace(self.a,host="H2")),"no")
    def test_v6_duda(self):self.assertEqual(p.solapamiento(self.a,replace(self.a,ip_host="::")),"indeterminado")


class CapasTest(unittest.TestCase):
    def setUp(self):self.c=ca.ejemplo()
    def test_permite(self):self.assertEqual(ca.alcance_l4(self.c)[0],ca.Estado.PERMITE)
    def test_denegacion(self):self.assertEqual(ca.alcance_l4([replace(self.c[0],estado=ca.Estado.DENIEGA)])[0],ca.Estado.DENIEGA)
    def test_faltante(self):self.assertEqual(ca.alcance_l4(self.c[:-1])[0],ca.Estado.DESCONOCIDO)
    def test_vencida(self):self.assertEqual(ca.alcance_l4([replace(c,vigente=False) for c in self.c])[0],ca.Estado.DESCONOCIDO)
    def test_evidencia(self):
        self.assertEqual(ca.alcance_l4([replace(c,evidencia=None) for c in self.c])[0],ca.Estado.DESCONOCIDO)
    def test_denegacion_no_vigente(self):self.assertEqual(ca.alcance_l4([replace(self.c[0],estado=ca.Estado.DENIEGA,vigente=False)])[0],ca.Estado.DESCONOCIDO)
    def test_app_separada(self):self.assertEqual(ca.evaluar(self.c,ca.Estado.DENIEGA)["l4"],"permite")
    def test_dup(self):
        with self.assertRaises(ValueError):ca.alcance_l4(self.c+self.c[:1])


class CloudTest(unittest.TestCase):
    def setUp(self):self.r=[cl.Regla("R1","gestion","tcp",22,22)]
    def test_sg_perm(self):self.assertEqual(cl.sg(self.r,"gestion","tcp",22),cl.Decision.PERMITE)
    def test_sg_den(self):self.assertEqual(cl.sg(self.r,"publica-sim","tcp",22),cl.Decision.DENIEGA)
    def test_sg_desconocido(self):self.assertEqual(cl.sg([],"gestion","tcp",22,False),cl.Decision.DESCONOCIDO)
    def test_sg_deny_invalido(self):
        with self.assertRaises(ValueError):cl.sg([replace(self.r[0],permite=False)],"gestion","tcp",22)
    def test_acl_primera(self):
        r=[replace(self.r[0],orden=20),cl.Regla("R2","gestion","tcp",22,22,False,10)]
        self.assertEqual(cl.acl(r,"gestion","tcp",22),cl.Decision.DENIEGA)
    def test_acl_incompleta(self):self.assertEqual(cl.acl(self.r,"gestion","tcp",22,False),cl.Decision.DESCONOCIDO)
    def test_orden_dup(self):
        with self.assertRaises(ValueError):cl.acl(self.r*2,"gestion","tcp",22)
    def test_proto(self):self.assertEqual(cl.sg(self.r,"gestion","udp",22),cl.Decision.DENIEGA)
    def test_frontera(self):self.assertEqual(cl.sg([cl.Regla("R1","app","tcp",100,200)],"app","tcp",200),cl.Decision.PERMITE)
    def test_consulta_invalida(self):
        with self.assertRaises(ValueError):cl.sg(self.r,"otro","tcp",22)


class ProxyTest(unittest.TestCase):
    def setUp(self):self.r=px.Ruta("R1","portal.lab.test","/estado","GET","api","publica-sim",True)
    def test_ok(self):self.assertFalse(px.revisar([self.r],{"api"})["R1"])
    def test_ausencia(self):self.assertIn("servicio_no_inventariado",px.revisar([self.r],set())["R1"])
    def test_gestion(self):self.assertIn("autenticacion_no_declarada",px.revisar([replace(self.r,zona="gestion",autenticacion_declarada=False)],{"api"})["R1"])
    def test_dup(self):
        with self.assertRaises(ValueError):px.revisar([self.r,replace(self.r,id="R2")],{"api"})
    def test_normalizacion(self):
        with self.assertRaises(ValueError):px.revisar([replace(self.r,prefijo="/%20")],{"api"})
    def test_host(self):
        with self.assertRaises(ValueError):px.revisar([replace(self.r,host="example.com")],{"api"})


class CertTest(unittest.TestCase):
    def setUp(self):self.c=ct.ejemplo()
    def test_proximo(self):self.assertEqual(ct.revisar(self.c,"portal.lab.test",T0),"renovacion_proxima")
    def test_vigente(self):self.assertEqual(ct.revisar(self.c,"portal.lab.test",T0,5),"vigencia_metadata_ok")
    def test_no_san(self):self.assertEqual(ct.revisar(self.c,"otro.lab.test",T0),"nombre_no_inventariado")
    def test_vencido(self):self.assertEqual(ct.revisar(self.c,"portal.lab.test",T0+timedelta(days=11)),"vencido")
    def test_futuro(self):self.assertEqual(ct.revisar(self.c,"portal.lab.test",T0-timedelta(days=6)),"aun_no_vigente")
    def test_sin_evidencia(self):self.assertEqual(ct.revisar(replace(self.c,evidencia=""),"portal.lab.test",T0),"sin_evidencia")
    def test_zona(self):
        with self.assertRaises(ValueError):ct.revisar(self.c,"portal.lab.test",T0.replace(tzinfo=None))


class SoftwareTest(unittest.TestCase):
    def setUp(self):self.c,self.a=sw.ejemplo()
    def test_conteo(self):self.assertEqual(sw.revisar(self.c,self.a)["componentes"],2)
    def test_ausente(self):self.assertEqual(sw.revisar(self.c,self.a)["sin_version"],["C2"])
    def test_directos(self):self.assertEqual(sw.revisar(self.c,self.a)["directos"],1)
    def test_arista(self):
        with self.assertRaises(ValueError):sw.revisar(self.c,[("C1","C3")])
    def test_dup(self):
        with self.assertRaises(ValueError):sw.revisar(self.c+self.c,self.a)
    def test_tag(self):self.assertEqual(sw.referencia_imagen("lab/app:1.0"),"sin_digest_explicito")
    def test_digest(self):self.assertEqual(sw.referencia_imagen("lab/app@sha256:"+"a"*64),"digest_explicito")


class IdentidadesTest(unittest.TestCase):
    def setUp(self):self.a=[ii.Permiso("svc","bd","leer")]
    def test_igual(self):self.assertEqual(ii.comparar(self.a,self.a,True)["coinciden"],tuple(self.a))
    def test_adicional(self):self.assertEqual(len(ii.comparar(self.a,self.a+[ii.Permiso("svc","archivo","borrar")],True)["adicionales"]),1)
    def test_ausente(self):self.assertEqual(ii.comparar(self.a,[],True)["ausentes"],tuple(self.a))
    def test_incompleto(self):self.assertIsNone(ii.comparar(self.a,[],False)["ausentes"])
    def test_dup(self):
        with self.assertRaises(ValueError):ii.comparar(self.a,self.a*2,True)


class DependenciasTest(unittest.TestCase):
    def setUp(self):self.n=[dp.Nodo("a","app",True),dp.Nodo("b","datos",False),dp.Nodo("c","app",True)]
    def test_transitiva(self):self.assertEqual(dp.impacto(self.n,[("a","b"),("c","a")],"b")["consumidores"],("a","c"))
    def test_ciclo(self):self.assertEqual(dp.impacto(self.n,[("a","b"),("b","a")],"b")["consumidores"],("a",))
    def test_sin_relacion(self):self.assertFalse(dp.impacto(self.n,[],"b")["consumidores"])
    def test_esenciales(self):self.assertEqual(dp.impacto(self.n,[("a","b")],"b")["esenciales"],("a",))
    def test_arista_invalida(self):
        with self.assertRaises(ValueError):dp.impacto(self.n,[("a","x")],"b")


class DerivaTest(unittest.TestCase):
    def setUp(self):self.a,self.b=dr.ejemplo()
    def test_nuevo(self):self.assertEqual(len(dr.comparar(self.a,self.b)["nuevos"]),1)
    def test_cambiado(self):self.assertEqual(len(dr.comparar(self.a,self.b)["cambiados"]),1)
    def test_ausencia_no_retiro(self):self.assertEqual(dr.comparar(self.a,self.b)["actual_desconocido"],(("VM2","HOST","bd"),))
    def test_retiro_observado(self):
        self.assertEqual(dr.comparar(self.a,replace(self.b,cobertura=frozenset({"VM1","VM2"})))["retirados_observados"],(("VM2","HOST","bd"),))
    def test_previo_desconocido(self):
        self.assertEqual(len(dr.comparar(replace(self.a,cobertura=frozenset()),self.b)["previo_desconocido"]),1)
    def test_igual(self):
        self.assertEqual(len(dr.comparar(self.a,replace(self.a,revision="S2"))["iguales"]),2)
    def test_same_rev(self):
        with self.assertRaises(ValueError):dr.comparar(self.a,self.a)
    def test_dup(self):
        with self.assertRaises(ValueError):dr.indexar(replace(self.a,entradas=self.a.entradas*2))


class MetricasTest(unittest.TestCase):
    def setUp(self):self.f=[me.Ficha("A1",T0,"equipo","E1"),me.Ficha("A2",T0-timedelta(days=8),"equipo","E2")]
    def test_cobertura(self):self.assertAlmostEqual(me.demo()["cobertura_fresca"],1/3)
    def test_vencida(self):self.assertEqual(me.demo()["vencida"],1)
    def test_desconocida(self):self.assertEqual(me.demo()["desconocida"],1)
    def test_vacio(self): self.assertIsNone(me.resumen([],[],T0,timedelta(days=7))["cobertura_fresca"])
    def test_ajeno(self):
        with self.assertRaises(ValueError):me.resumen(["A1"],self.f,T0,timedelta(days=7))
    def test_sin_evidencia(self):self.assertEqual(me.resumen(["A1"],[replace(self.f[0],evidencia=None)],T0,timedelta(days=7))["desconocida"],1)
    def test_futura(self):
        with self.assertRaises(ValueError):me.resumen(["A1"],[replace(self.f[0],ultima=T0+timedelta(seconds=1))],T0,timedelta(days=7))
    def test_excepcion(self):self.assertEqual(me.estado_excepcion(me.Excepcion("E1","equipo",T0+timedelta(days=1),"E2"),T0),"vigente_documental")
    def test_excepcion_fin(self):self.assertEqual(me.estado_excepcion(me.Excepcion("E1","equipo",T0,"E2"),T0),"vencida")
    def test_excepcion_no_aprobada(self):self.assertEqual(me.estado_excepcion(me.Excepcion("E1","",T0,""),T0),"sin_aprobacion_documentada")


class IntegracionTest(unittest.TestCase):
    def test_no_inferir(self):self.assertEqual(it.ejecutar()["alcance_modelado"],"desconocido")
    def test_discrepancia(self):self.assertEqual(it.ejecutar()["discrepancias"],(("VM1","APP","api"),))
    def test_ausente(self):self.assertEqual(it.ejecutar()["sin_observacion"],(("VM2","DB","bd"),))
    def test_cobertura(self):self.assertEqual((it.ejecutar()["cubiertos"],it.ejecutar()["universo"]),(1,3))
    def test_reproducible(self):self.assertEqual(it.ejecutar(),it.ejecutar())


if __name__=="__main__":
    unittest.main()
