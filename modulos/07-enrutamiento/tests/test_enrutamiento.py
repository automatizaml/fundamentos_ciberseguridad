import sys
from pathlib import Path
import unittest,struct
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
from rutas import Ruta,TABLA,elegir,lookup
import politica_rutas as pr
import grafo_rutas as gr
import reenvio as rv
import nat_estado as ne
import dnat_modelo as dn
import mtu
import icmp_binario as ic
import pcap_ruta as pc
import diagnostico as dg


class Rutas(unittest.TestCase):
    def test_lpm(self): self.assertEqual(lookup("198.51.100.71",TABLA)["prefijo"],"198.51.100.64/26")
    def test_metrica_no_antes(self): self.assertEqual(lookup("198.51.100.71",TABLA)["metrica"],99)
    def test_blackhole(self): self.assertEqual(lookup("198.51.100.70",TABLA)["estado"],"blackhole")
    def test_defecto(self): self.assertEqual(lookup("203.0.113.8",TABLA)["prefijo"],"0.0.0.0/0")
    def test_conectada(self): self.assertEqual(lookup("192.0.2.10",TABLA)["siguiente_salto"],"192.0.2.10")
    def test_v6(self): self.assertEqual(lookup("2001:db8:7::5",TABLA)["prefijo"],"2001:db8:7::/64")
    def test_v6_defecto(self): self.assertEqual(lookup("2001:db8:8::1",TABLA)["siguiente_salto"],"fe80::1")
    def test_sin_ruta(self): self.assertEqual(lookup("192.0.2.1",[])["estado"],"sin_ruta")
    def test_familia(self): self.assertEqual(elegir("::1",[Ruta("0.0.0.0/0","a")]),[])
    def test_metrica(self):
        r=[Ruta("192.0.2.0/24","a",metrica=20),Ruta("192.0.2.0/24","b",metrica=5)]
        self.assertEqual(lookup("192.0.2.1",r)["interfaz"],"b")
    def test_empate(self):
        r=[Ruta("192.0.2.0/24","a"),Ruta("192.0.2.0/24","b")]
        self.assertEqual(lookup("192.0.2.1",r)["estado"],"empate")
    def test_host_bits(self):
        with self.assertRaises(ValueError): Ruta("192.0.2.1/24","a")
    def test_metrica_invalida(self):
        with self.assertRaises(ValueError): Ruta("192.0.2.0/24","a",metrica=-1)
    def test_via_invalida(self):
        with self.assertRaises(ValueError): Ruta("192.0.2.0/24","a","::1")


class Politica(unittest.TestCase):
    def test_especial(self): self.assertEqual(pr.resolver("10.7.2.8","203.0.113.3",0,pr.REGLAS,pr.TABLAS)["tabla"],"especial")
    def test_fallback(self):
        r=pr.resolver("10.7.2.8","198.51.100.5",0,pr.REGLAS,pr.TABLAS)
        self.assertEqual(r["tabla"],"principal");self.assertEqual(len(r["pasos"]),2)
    def test_restriccion(self): self.assertEqual(pr.resolver("10.7.2.8","203.0.113.3",7,pr.REGLAS,pr.TABLAS)["estado"],"unreachable")
    def test_otra_fuente(self): self.assertEqual(pr.resolver("10.7.1.8","203.0.113.3",0,pr.REGLAS,pr.TABLAS)["tabla"],"principal")
    def test_prioridad_duplicada(self):
        with self.assertRaises(ValueError): pr.resolver("10.7.1.8","203.0.113.3",0,[pr.Regla(1,"principal"),pr.Regla(1,"especial")],pr.TABLAS)
    def test_tabla_faltante(self):
        with self.assertRaises(ValueError): pr.resolver("10.7.1.8","203.0.113.3",0,[pr.Regla(1,"ausente")],pr.TABLAS)
    def test_v6(self):
        self.assertEqual(pr.resolver("2001:db8::1","2001:db8::2",0,[pr.Regla(1,"v6")],{"v6":[Ruta("::/0","v6")]})["estado"],"unicast")


class Grafo(unittest.TestCase):
    def test_camino(self): self.assertEqual(gr.camino(gr.G,"R1","R4"),{"costo":25,"camino":["R1","R2","R3","R4"]})
    def test_cambio(self):
        g={k:v.copy() for k,v in gr.G.items()};del g["R2"]["R3"];del g["R3"]["R2"]
        self.assertEqual(gr.camino(g,"R1","R4")["costo"],40)
    def test_desconectado(self): self.assertIsNone(gr.camino({"A":{},"B":{}},"A","B"))
    def test_mismo(self): self.assertEqual(gr.camino(gr.G,"R1","R1")["costo"],0)
    def test_peso(self):
        with self.assertRaises(ValueError): gr.camino({"A":{"B":-1},"B":{}},"A","B")
    def test_nodo(self):
        with self.assertRaises(ValueError): gr.camino({"A":{"C":1},"B":{}},"A","B")


class Reenvio(unittest.TestCase):
    def s(self,ttl=64,largo=1200,df=True):
        return rv.simular("192.0.2.10","203.0.113.20",ttl,largo,df,rv.ROUTERS,"R1",rv.ENLACES)
    def test_entrega(self): self.assertEqual(self.s()["ttl"],62)
    def test_excede(self): self.assertEqual(self.s(1)["estado"],"tiempo_excedido")
    def test_excede_segundo(self):
        r=self.s(2);self.assertEqual(len(r["pasos"]),2);self.assertEqual(r["estado"],"tiempo_excedido")
    def test_df(self): self.assertEqual(self.s(largo=1450)["estado"],"fragmentacion_necesaria")
    def test_fragmentaria(self): self.assertEqual(self.s(largo=1450,df=False)["estado"],"requeriria_fragmentacion_ipv4")
    def test_exacta(self): self.assertEqual(self.s(largo=1400)["estado"],"entregado_modelo")
    def test_sin_ruta(self):
        r=rv.simular("192.0.2.10","198.51.100.20",64,100,True,rv.ROUTERS,"R1",rv.ENLACES)
        self.assertEqual(r["estado"],"sin_ruta")
    def test_v6_packet_too_big(self):
        r=rv.simular("2001:db8::1","2001:db8:1::1",64,1450,False,{"R":[Ruta("::/0","a")]}, "R",{("R","a"):("DESTINO",1400)})
        self.assertEqual(r["estado"],"packet_too_big")
    def test_limite(self):
        r=rv.simular("192.0.2.10","203.0.113.20",64,100,True,rv.ROUTERS,"R1",rv.ENLACES,1)
        self.assertEqual(r["estado"],"limite_simulacion")
    def test_invalido(self):
        with self.assertRaises(ValueError): self.s(0)


class Nat(unittest.TestCase):
    def setUp(self):
        self.t=[0];self.n=ne.NAT("192.0.2.5",lambda:self.t[0],(40000,40001))
        self.a=ne.Flujo("TCP","10.7.1.10",53000,"203.0.113.20",443)
        self.b=ne.Flujo("TCP","10.7.1.11",53000,"203.0.113.20",443)
    def test_salida(self): self.assertEqual(self.n.salida(self.a),ne.Flujo("TCP","192.0.2.5",40000,"203.0.113.20",443))
    def test_colision(self): self.n.salida(self.a);self.assertEqual(self.n.salida(self.b).sport,40001)
    def test_reutilizacion(self): self.assertEqual(self.n.salida(self.a),self.n.salida(self.a))
    def test_retorno(self):
        self.n.salida(self.a)
        self.assertEqual(self.n.retorno(ne.Flujo("TCP","203.0.113.20",443,"192.0.2.5",40000)).destino,"10.7.1.10")
    def test_peer_distinto(self):
        self.n.salida(self.a);self.assertIsNone(self.n.retorno(ne.Flujo("TCP","203.0.113.21",443,"192.0.2.5",40000)))
    def test_proto_distinto(self):
        self.n.salida(self.a);self.assertIsNone(self.n.retorno(ne.Flujo("UDP","203.0.113.20",443,"192.0.2.5",40000)))
    def test_expira(self):
        self.n.salida(self.a);self.t[0]=30;self.assertIsNone(self.n.retorno(ne.Flujo("TCP","203.0.113.20",443,"192.0.2.5",40000)))
    def test_refresh(self):
        self.n.salida(self.a);self.t[0]=29;self.n.salida(self.a);self.t[0]=30
        self.assertIsNotNone(self.n.retorno(ne.Flujo("TCP","203.0.113.20",443,"192.0.2.5",40000)))
    def test_pool(self):
        self.n.salida(self.a);self.n.salida(self.b)
        with self.assertRaises(RuntimeError): self.n.salida(ne.Flujo("TCP","10.7.1.12",53000,"203.0.113.20",443))
    def test_espacios(self):
        a=self.n.salida(self.a);b=self.n.salida(ne.Flujo("UDP",self.a.origen,self.a.sport,self.a.destino,self.a.dport))
        self.assertEqual(a.sport,b.sport)
    def test_no_publica(self): self.assertIsNone(self.n.retorno(ne.Flujo("TCP","203.0.113.20",443,"192.0.2.7",40000)))
    def test_invalidos(self):
        with self.assertRaises(ValueError): ne.Flujo("TCP","10.7.1.1",0,"203.0.113.20",443)


class Dnat(unittest.TestCase):
    def test_permite(self):
        r=dn.decidir(ne.Flujo("TCP","198.51.100.10",51000,"192.0.2.5",443),dn.REGLAS)
        self.assertEqual(r["estado"],"permitido_modelo");self.assertEqual(r["tupla_traducida"].dport,8443)
    def test_denegado(self): self.assertEqual(dn.decidir(ne.Flujo("TCP","203.0.113.10",51000,"192.0.2.5",443),dn.REGLAS)["estado"],"denegado_modelo")
    def test_ausente(self): self.assertEqual(dn.decidir(ne.Flujo("TCP","198.51.100.10",51000,"192.0.2.5",5432),dn.REGLAS)["estado"],"sin_publicacion")
    def test_ambigua(self):
        with self.assertRaises(ValueError): dn.decidir(ne.Flujo("TCP","198.51.100.10",51000,"192.0.2.5",443),dn.REGLAS*2)
    def test_udp_distinto(self): self.assertEqual(dn.decidir(ne.Flujo("UDP","198.51.100.10",51000,"192.0.2.5",443),dn.REGLAS)["estado"],"sin_publicacion")


class Mtu(unittest.TestCase):
    def test_mss(self): self.assertEqual(mtu.presupuesto(1400,20,20),1360)
    def test_udp6(self): self.assertEqual(mtu.presupuesto(1400,40,8),1352)
    def test_extra(self): self.assertEqual(mtu.presupuesto(1500,20,20,50),1410)
    def test_fragmentos(self):
        f=mtu.fragmentos(3000,1400);self.assertEqual([x["datos"] for x in f],[1376,1376,248])
        self.assertEqual([x["offset8"] for x in f],[0,172,344]);self.assertFalse(f[-1]["mf"])
    def test_df(self): self.assertIsNone(mtu.fragmentos(3000,1400,True))
    def test_exacta(self): self.assertEqual(mtu.fragmentos(1380,1400)[0]["total"],1400)
    def test_limite(self):
        f=mtu.fragmentos(65515,1500);self.assertEqual(sum(x["datos"] for x in f),65515)
        self.assertTrue(all(x["total"]<=1500 for x in f))
    def test_invalido(self):
        with self.assertRaises(ValueError): mtu.fragmentos(70000,1400)


class ICMP(unittest.TestCase):
    def test_vector(self): self.assertEqual(ic.checksum(bytes.fromhex("00 01 f2 03 f4 f5 f6 f7")),0x220d)
    def test_echo(self):
        m=ic.mensaje(8,0,b"\x00\x07\x00\x01",b"SAD-DEMO");r=ic.leer(m)
        self.assertTrue(r["valido"]);self.assertEqual(r["id"],7);self.assertEqual(r["secuencia"],1)
    def test_impar(self): self.assertTrue(ic.leer(ic.mensaje(8,0,b"\0"*4,b"a"))["valido"])
    def test_alterado(self):
        m=ic.mensaje(8,0,b"\0"*4,b"x");self.assertFalse(ic.leer(m[:-1]+b"y")["valido"])
    def test_fragmentacion(self): self.assertEqual(ic.leer(ic.mensaje(3,4,struct.pack("!HH",0,1400),b""))["mtu"],1400)
    def test_v6(self):
        s,d="2001:db8::1","2001:db8::2";m=ic.mensaje(128,0,b"\0"*4,b"x",s,d)
        self.assertTrue(ic.leer(m,6,s,d)["valido"]);self.assertFalse(ic.leer(m,6,s,"2001:db8::3")["valido"])
    def test_v6_mtu(self):
        s,d="2001:db8::1","2001:db8::2";m=ic.mensaje(2,0,struct.pack("!I",1280),b"",s,d)
        self.assertEqual(ic.leer(m,6,s,d)["mtu"],1280)
    def test_falta_contexto(self):
        with self.assertRaises(ValueError): ic.leer(bytes(8),6)
    def test_largo(self):
        with self.assertRaises(ValueError): ic.leer(bytes(7))


class Pcap(unittest.TestCase):
    def test_tamano(self): self.assertEqual(len(pc.muestra()),1882)
    def test_cabecera(self): self.assertEqual(struct.unpack_from("<IHHIIII",pc.muestra()),(0xa1b2c3d4,2,4,0,0,65535,1))
    def test_longitudes(self):
        m=pc.muestra();pos=24
        for f in pc.tramas():
            _,_,n,o=struct.unpack_from("<IIII",m,pos);self.assertEqual(n,o);self.assertEqual(f,m[pos+16:pos+16+n]);pos+=16+n
        self.assertEqual(pos,len(m))
    def test_ip(self):
        for f in pc.tramas(): self.assertEqual(ic.checksum(f[14:34]),0)
    def test_icmp(self):
        for f in pc.tramas():
            n=struct.unpack_from("!H",f,16)[0]
            if f[23]==1: self.assertTrue(ic.leer(f[34:14+n])["valido"])
    def test_cita_ttl(self):
        a=pc.tramas();self.assertEqual(a[3][42:70],a[2][14:42]);self.assertEqual(a[2][22],1)
    def test_mtu(self):
        a=pc.tramas();n=struct.unpack_from("!H",a[5],16)[0]
        self.assertEqual(ic.leer(a[5][34:14+n])["mtu"],1400);self.assertEqual(a[5][42:70],a[4][14:42])
    def test_df(self): self.assertEqual(struct.unpack_from("!H",pc.tramas()[4],20)[0],0x4000)


class Diagnostico(unittest.TestCase):
    def test_fallo(self): self.assertEqual(dg.analizar(dict(dns=True,ruta=True,tcp=False,tls=None,http=None))["fase"],"tcp")
    def test_incompleto(self): self.assertEqual(dg.analizar(dict(dns=True,ruta=None,tcp=None,tls=None,http=None))["estado"],"evidencia_incompleta")
    def test_inconsistente(self): self.assertEqual(dg.analizar(dict(dns=True,ruta=False,tcp=True,tls=None,http=None))["estado"],"inconsistente")
    def test_fases(self): self.assertEqual(dg.analizar(dict(dns=True,ruta=True,tcp=True,tls=True,http=True))["estado"],"fases_observadas")
    def test_esquema(self):
        with self.assertRaises(ValueError): dg.analizar({"dns":1})


if __name__=="__main__": unittest.main()
