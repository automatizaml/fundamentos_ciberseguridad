import sys,unittest
from pathlib import Path
from dataclasses import replace
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
import politica as p
import auditar_reglas as ar
import estado as e
import segmentacion as s
import wg_prefijos as w
import proxy_politica as pp
import limite as l
import zero_trust as z
import eventos as ev
import exposicion as ex
import proxy_local as pl

class Politica(unittest.TestCase):
    def setUp(self):
        self.web=p.Paquete("198.51.100.4","192.0.2.10","tcp","input",443,51000)
    def test_web(self): self.assertEqual(p.decidir(self.web,p.REGLAS)["regla"],"web4")
    def test_default(self): self.assertEqual(p.decidir(replace(self.web,dport=22),p.REGLAS)["accion"],"deny")
    def test_udp(self): self.assertEqual(p.decidir(replace(self.web,proto="udp"),p.REGLAS)["accion"],"deny")
    def test_forward(self): self.assertEqual(p.decidir(replace(self.web,cadena="forward"),p.REGLAS)["accion"],"deny")
    def test_ipv6(self): self.assertEqual(p.decidir(p.Paquete("2001:db8:9::4","2001:db8:8::10","tcp","input",443,1),p.REGLAS)["regla"],"web6")
    def test_ordena(self): self.assertEqual(p.decidir(self.web,[replace(p.REGLAS[0],id="bloquea",accion="deny"),*p.REGLAS])["regla"],"bloquea")
    def test_familias(self):
        with self.assertRaises(ValueError): replace(self.web,dst="::1")
    def test_puerto(self):
        with self.assertRaises(ValueError): replace(self.web,sport=0)
    def test_icmp(self):
        with self.assertRaises(ValueError): replace(self.web,proto="icmp")
    def test_icmp_familia(self):
        with self.assertRaises(ValueError): p.Paquete("::1","::2","icmp","input")
    def test_regla_cidr(self):
        with self.assertRaises(ValueError): replace(p.REGLAS[0],src="192.0.2.3/24")
    def test_ids(self):
        with self.assertRaises(ValueError): p.decidir(self.web,[p.REGLAS[0]]*2)
    def test_dport_limite(self):
        for x,ok in [(442,False),(443,True),(444,False)]:
            with self.subTest(x=x): self.assertEqual(p.REGLAS[0].coincide(replace(self.web,dport=x)),ok)

class Auditor(unittest.TestCase):
    def setUp(self):
        self.a=p.Regla("a","forward","10.8.0.0/16","10.8.3.0/24","tcp","deny",(5000,6000))
        self.b=p.Regla("b","forward","10.8.2.0/24","10.8.3.20/32","tcp","allow",(5432,5432))
    def test_cubre(self): self.assertTrue(ar.cubre(self.a,self.b))
    def test_conflicto(self): self.assertEqual(ar.auditar([self.a,self.b])[0]["tipo"],"conflicto")
    def test_redundancia(self): self.assertEqual(ar.auditar([self.a,replace(self.b,accion="deny")])[0]["tipo"],"redundante")
    def test_inverso(self): self.assertEqual(ar.auditar([self.b,self.a]),[])
    def test_parcial(self): self.assertFalse(ar.cubre(self.a,replace(self.b,puertos=(4999,5001))))
    def test_otra_cadena(self): self.assertFalse(ar.cubre(self.a,replace(self.b,cadena="input")))
    def test_udp(self): self.assertFalse(ar.cubre(self.a,replace(self.b,proto="udp")))
    def test_any(self): self.assertTrue(ar.cubre(replace(self.a,proto="any",puertos=None),self.b))
    def test_otra_familia(self): self.assertFalse(ar.cubre(self.a,p.REGLAS[1]))

class Estado(unittest.TestCase):
    def setUp(self):
        self.t=[0];self.s=e.Estado(lambda:self.t[0],ttl=30,capacidad=1)
        self.f=e.Flujo("app","tcp","10.8.2.10",51000,"10.8.3.20",5432)
    def abrir(self):
        self.assertEqual(self.s.procesar(self.f,"SYN",True),"nuevo")
        self.assertEqual(self.s.procesar(self.f.reverso(),"SYNACK"),"permitido_estado")
        self.assertEqual(self.s.procesar(self.f,"ACK"),"permitido_estado")
    def test_handshake(self):
        self.abrir();self.assertEqual(self.s.procesar(self.f.reverso(),"DATOS"),"permitido_estado")
    def test_ack_no_estado(self): self.assertEqual(self.s.procesar(self.f,"ACK",True),"denegado_sin_estado")
    def test_sin_politica(self): self.assertEqual(self.s.procesar(self.f,"SYN"),"denegado_sin_estado")
    def test_reverso_sin_estado(self): self.assertEqual(self.s.procesar(self.f.reverso(),"SYNACK"),"denegado_sin_estado")
    def test_transicion(self):
        self.s.procesar(self.f,"SYN",True);self.assertEqual(self.s.procesar(self.f,"DATOS"),"denegado_transicion")
    def test_expira(self):
        self.abrir();self.t[0]=30;self.assertEqual(self.s.procesar(self.f.reverso(),"DATOS"),"denegado_sin_estado")
    def test_renovacion(self):
        self.abrir();self.t[0]=29;self.s.procesar(self.f,"DATOS");self.t[0]=30
        self.assertEqual(self.s.procesar(self.f.reverso(),"DATOS"),"permitido_estado")
    def test_capacidad(self):
        self.abrir();self.assertEqual(self.s.procesar(replace(self.f,sport=51001),"SYN",True),"denegado_capacidad")
    def test_cierra(self):
        self.abrir();self.assertEqual(self.s.procesar(self.f,"CERRAR"),"cerrado")
        self.assertEqual(self.s.procesar(self.f.reverso(),"DATOS"),"denegado_sin_estado")
    def test_zona(self):
        self.abrir();self.assertEqual(self.s.procesar(replace(self.f.reverso(),zona="otra"),"DATOS"),"denegado_sin_estado")
    def test_udp(self):
        f=replace(self.f,proto="udp");self.assertEqual(self.s.procesar(f,"DATAGRAMA",True),"nuevo")
        self.assertEqual(self.s.procesar(f.reverso(),"DATAGRAMA"),"permitido_estado")
    def test_reloj(self):
        self.t[0]=5;self.s.procesar(self.f,"SYN",True);self.t[0]=4
        with self.assertRaises(ValueError): self.s.procesar(self.f,"SYN")
    def test_retransmision(self):
        self.s.procesar(self.f,"SYN",True);self.assertEqual(self.s.procesar(self.f,"SYN"),"permitido_estado")
    def test_no_refresca_invalido(self):
        self.s.procesar(self.f,"SYN",True);self.t[0]=29;self.s.procesar(self.f,"DATOS");self.t[0]=30
        self.assertEqual(self.s.procesar(self.f.reverso(),"SYNACK"),"denegado_sin_estado")

class Segmentacion(unittest.TestCase):
    def test_conforme(self): self.assertEqual(s.verificar(s.REQUERIDOS),dict(faltantes=[],prohibidos=[],sin_justificacion=[]))
    def test_faltante(self):
        a=s.Arista("internet","proxy","https")
        self.assertEqual(s.verificar(s.REQUERIDOS-{a})["faltantes"],[a])
    def test_prohibido(self):
        a=s.Arista("proxy","datos","postgres-tls")
        self.assertEqual(s.verificar(s.REQUERIDOS|{a})["prohibidos"],[a])
    def test_no_infiere(self):
        self.assertEqual(s.verificar(s.REQUERIDOS)["prohibidos"],[])
    def test_extra(self):
        a=s.Arista("proxy","gestion","ssh")
        self.assertEqual(s.verificar(s.REQUERIDOS|{a})["sin_justificacion"],[a])
    def test_contradiccion(self):
        with self.assertRaises(ValueError): s.verificar(set(),s.REQUERIDOS,s.REQUERIDOS)
    def test_zona(self):
        with self.assertRaises(ValueError): s.verificar({s.Arista("otra","app","ssh")})

class WireGuard(unittest.TestCase):
    def test_lpm(self): self.assertEqual(w.seleccionar("10.8.4.7",w.PEERS),"gestion")
    def test_sede(self): self.assertEqual(w.seleccionar("10.8.2.7",w.PEERS),"sede")
    def test_ipv6(self): self.assertEqual(w.seleccionar("2001:db8:8:4::7",w.PEERS),"gestion")
    def test_fuera(self): self.assertIsNone(w.seleccionar("203.0.113.7",w.PEERS))
    def test_entrada(self): self.assertTrue(w.acepta_origen("gestion","10.8.4.7",w.PEERS))
    def test_entrada_otra(self): self.assertFalse(w.acepta_origen("sede","10.8.4.7",w.PEERS))
    def test_sin_identidad(self): self.assertFalse(w.acepta_origen(None,"203.0.113.7",w.PEERS))
    def test_duplicado(self):
        with self.assertRaises(ValueError): w.seleccionar("10.8.4.7",[*w.PEERS,w.Peer("tercero",("10.8.4.0/24",))])
    def test_prefijo_invalido(self):
        with self.assertRaises(ValueError): w.seleccionar("10.8.4.7",[w.Peer("a",("10.8.4.1/24",))])

class Proxy(unittest.TestCase):
    def test_externo(self): self.assertEqual(pp.decidir("198.51.100.4",pp.HOST,"/salud","GET","10.8.4.7")["cliente"],"198.51.100.4")
    def test_confiable(self): self.assertEqual(pp.decidir("10.8.1.10",pp.HOST,"/salud","GET","198.51.100.4")["cliente"],"198.51.100.4")
    def test_cadena(self): self.assertEqual(pp.decidir("10.8.1.10",pp.HOST,"/salud","GET","192.0.2.1, 192.0.2.2")["estado"],400)
    def test_host(self): self.assertEqual(pp.decidir("198.51.100.4","otro.invalid","/salud","GET")["estado"],421)
    def test_path_percent(self): self.assertEqual(pp.decidir("198.51.100.4",pp.HOST,"/%73alud","GET")["estado"],400)
    def test_path_desconocido(self): self.assertEqual(pp.decidir("198.51.100.4",pp.HOST,"/salud/otra","GET")["estado"],404)
    def test_metodo(self): self.assertEqual(pp.decidir("198.51.100.4",pp.HOST,"/salud","POST")["estado"],405)
    def test_peer(self): self.assertEqual(pp.decidir("invalido",pp.HOST,"/salud","GET")["estado"],400)
    def test_ipv6(self): self.assertEqual(pp.decidir("2001:db8:8:1::10",pp.HOST,"/salud","HEAD","2001:db8:9::7")["cliente"],"2001:db8:9::7")

class Limite(unittest.TestCase):
    def setUp(self): self.t=[0];self.l=l.Limite(lambda:self.t[0],capacidad=3,max_claves=1,retencion=10)
    def test_rafaga(self): self.assertEqual([self.l.permitir("a")["permitido"] for _ in range(4)],[True,True,True,False])
    def test_relleno(self):
        self.l.permitir("a",3);self.t[0]=2;self.assertTrue(self.l.permitir("a",2)["permitido"])
    def test_costo_no_consumido(self):
        self.l.permitir("a",2);self.assertFalse(self.l.permitir("a",2)["permitido"]);self.assertTrue(self.l.permitir("a")["permitido"])
    def test_satura(self):
        self.l.permitir("a");self.assertEqual(self.l.permitir("b")["motivo"],"capacidad")
    def test_expira(self):
        self.l.permitir("a");self.t[0]=10;self.assertTrue(self.l.permitir("b")["permitido"])
    def test_maximo(self):
        self.l.permitir("a",3);self.t[0]=100;self.assertEqual(self.l.permitir("a")["tokens"],2)
    def test_reloj(self):
        self.t[0]=3;self.l.permitir("a");self.t[0]=1
        with self.assertRaises(ValueError): self.l.permitir("a")
    def test_retencion(self):
        with self.assertRaises(ValueError): l.Limite(lambda:0,capacidad=5,retencion=4)
    def test_clave(self):
        with self.assertRaises(ValueError): self.l.permitir("")

class ZeroTrust(unittest.TestCase):
    def setUp(self):
        self.c=z.Contexto("u-7","empresa-a","firmante",True,True,True,False,120,"bajo")
        self.r=z.Recurso("d1","empresa-a","documento")
    def test_permite(self): self.assertEqual(z.decidir(self.c,self.r,"firmar",50),(True,"permitido"))
    def test_tenant(self): self.assertEqual(z.decidir(self.c,replace(self.r,tenant="empresa-b"),"leer",50),(False,"tenant"))
    def test_expira(self): self.assertEqual(z.decidir(self.c,self.r,"leer",120),(False,"sesion"))
    def test_revocado(self): self.assertEqual(z.decidir(replace(self.c,revocado=True),self.r,"leer",50),(False,"sesion"))
    def test_riesgo(self): self.assertEqual(z.decidir(replace(self.c,riesgo="desconocido"),self.r,"leer",50),(False,"riesgo_o_desconocido"))
    def test_mfa(self): self.assertEqual(z.decidir(replace(self.c,mfa=False),self.r,"firmar",50),(False,"mfa"))
    def test_identidad(self): self.assertEqual(z.decidir(replace(self.c,identidad_verificada=False),self.r,"leer",50),(False,"identidad"))
    def test_postura(self): self.assertEqual(z.decidir(replace(self.c,dispositivo_gestionado=False),self.r,"leer",50),(False,"postura"))
    def test_permiso(self): self.assertEqual(z.decidir(replace(self.c,rol="lector"),self.r,"firmar",50),(False,"permiso"))
    def test_rol_ignorado(self): self.assertEqual(z.decidir(replace(self.c,rol="otro"),self.r,"leer",50),(False,"permiso"))
    def test_tipo(self):
        with self.assertRaises(ValueError): z.decidir(replace(self.c,mfa="true"),self.r,"leer",0)

class Eventos(unittest.TestCase):
    def test_resumen(self):
        conteo,rutas=ev.resumir(ev.FIXTURE);self.assertEqual(sum(conteo.values()),5)
        self.assertEqual(rutas["s1"][-1],(3,"pdp","deny"))
    def test_extra(self):
        with self.assertRaises(ValueError): ev.validar(ev.FIXTURE[0][:-1]+',"token":"x"}')
    def test_duplicado(self):
        with self.assertRaises(ValueError): ev.validar(ev.FIXTURE[0][:-1]+',"id":"s9"}')
    def test_json(self):
        with self.assertRaises(ValueError): ev.validar("no-json")
    def test_id(self):
        with self.assertRaises(ValueError): ev.validar(ev.FIXTURE[0].replace("s1","id con espacios"))
    def test_dominio(self):
        with self.assertRaises(ValueError): ev.validar(ev.FIXTURE[0].replace("edge","otro"))
    def test_tope(self):
        with self.assertRaises(ValueError): ev.resumir([ev.FIXTURE[0]]*1001)
    def test_ts_bool(self):
        with self.assertRaises(ValueError): ev.validar(ev.FIXTURE[0].replace('"ts":1','"ts":true'))

class Exposicion(unittest.TestCase):
    def test_db(self): self.assertEqual(ex.clasificar(ex.Servicio("db","::",5432,"tcp",True)),"revisar_publicacion_fuera_contrato")
    def test_wildcard_v4(self): self.assertEqual(ex.clasificar(ex.Servicio("proxy","0.0.0.0",443,"tcp",True)),"revisar_wildcard")
    def test_wildcard_v6(self): self.assertEqual(ex.clasificar(ex.Servicio("proxy","::",443,"tcp",True)),"revisar_wildcard")
    def test_local(self): self.assertEqual(ex.clasificar(ex.Servicio("api","127.0.0.1",8000,"tcp",False)),"loopback_declarado")
    def test_contradice(self): self.assertEqual(ex.clasificar(ex.Servicio("proxy","127.0.0.1",443,"tcp",True)),"revisar_contradiccion")
    def test_gestion(self): self.assertEqual(ex.clasificar(ex.Servicio("ssh","10.8.4.10",22,"tcp",False)),"gestion_declarada")
    def test_invalido(self):
        with self.assertRaises(ValueError): ex.clasificar(ex.Servicio("proxy","::",0,"tcp",True))

class Local(unittest.TestCase):
    def test_propio(self): self.assertEqual(pl.ejecutar(),(200,b"backend-sintetico"))
    def test_ruta(self): self.assertEqual(pl.ejecutar(path="/otra"),(404,b"fuera-de-contrato"))
    def test_host(self): self.assertEqual(pl.ejecutar(host="otro.invalid"),(404,b"fuera-de-contrato"))

if __name__=="__main__": unittest.main()
