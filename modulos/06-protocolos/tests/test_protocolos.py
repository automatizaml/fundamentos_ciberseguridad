import sys
from pathlib import Path
import unittest
import struct
import socket
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
import tcp_secuencias as ts
import tcp_loopback as tl
import udp_datagramas as ud
import dns_binario as db
import dns_cache as dc
import dhcp_concesion as dh
import http_local as hl
import quic_modelo as qu
import latencia as la
import pcap_protocolos as pc


class TCP(unittest.TestCase):
    def test_syn(self): self.assertEqual(ts.siguiente(1000,0,True),1001)
    def test_fin(self): self.assertEqual(ts.siguiente(1121,0,False,True),1122)
    def test_ack(self): self.assertEqual(ts.siguiente(1000,0),1000)
    def test_datos(self): self.assertEqual(ts.siguiente(1001,120),1121)
    def test_wrap(self): self.assertEqual(ts.siguiente(2**32-1,1),0)
    def test_seq_invalida(self):
        with self.assertRaises(ValueError): ts.siguiente(-1,2)
    def test_datos_invalidos(self):
        with self.assertRaises(ValueError): ts.siguiente(0,-1)
    def test_tipo(self):
        with self.assertRaises(ValueError): ts.siguiente(True,2)
    def test_ejemplo(self): self.assertEqual(ts.ejemplo()[-1]["ack"],5002)
    def test_cabecera(self):
        r=ts.cabecera(struct.pack("!HHIIBBHHH",1,2,3,4,0x50,0x12,8,0,0))
        self.assertEqual(r["flags"],["ACK","SYN"])
    def test_truncada(self):
        with self.assertRaises(ValueError): ts.cabecera(bytes(19))
    def test_offset(self):
        with self.assertRaises(ValueError): ts.cabecera(bytes(20))
    def test_loopback(self):
        r=tl.demo();self.assertEqual(r["mensajes"],["SAD-uno","SAD-dos"])
        self.assertEqual(r["respuesta"],"OK");self.assertTrue(r["fin_escritura"])
    def test_limite(self):
        with self.assertRaises(ValueError): tl.codificar(b"a"*1025)
    def test_vacio(self):
        with self.assertRaises(ValueError): tl.codificar(b"")
    def test_eof(self):
        a,b=socket.socketpair()
        with a,b:
            a.sendall(b"ab");a.shutdown(socket.SHUT_WR)
            with self.assertRaises(EOFError): tl.leer_exacto(b,4)
    def test_recibir_longitud(self):
        a,b=socket.socketpair()
        with a,b:
            a.sendall(struct.pack("!I",1025))
            with self.assertRaises(ValueError): tl.recibir(b)
    def test_recibir_parcial(self):
        a,b=socket.socketpair()
        with a,b:
            a.sendall(tl.codificar(b"SAD"))
            self.assertEqual(tl.recibir(b),b"SAD")


class UDP(unittest.TestCase):
    def test_local(self):
        r=ud.demo();self.assertCountEqual(r["mensajes"],["SAD-A","SAD-B"]);self.assertTrue(r["pares_correctos"])
    def test_hueco(self): self.assertEqual(ud.observar_ids([1,2,3],[1,3])["faltantes"],[2])
    def test_duplicado(self): self.assertEqual(ud.observar_ids([1,2],[1,1,2])["duplicados"],[1])
    def test_orden(self): self.assertTrue(ud.observar_ids([1,2],[2,1])["desorden"])
    def test_extra(self): self.assertEqual(ud.observar_ids([1],[1,4])["inesperados"],[4])
    def test_valido(self): self.assertFalse(ud.observar_ids([1,2],[1,2])["desorden"])
    def test_referencia(self):
        with self.assertRaises(ValueError): ud.observar_ids([1,1],[1])


class DNS(unittest.TestCase):
    def test_muestra(self):
        r=db.leer(db.muestra());self.assertEqual(r["respuestas"][0]["valor"],"192.0.2.10")
        self.assertEqual(r["respuestas"][0]["ttl"],300)
    def test_comprimido(self):
        r=db.leer(db.muestra());self.assertEqual(r["pregunta"],r["respuestas"][0]["nombre"])
    def test_flags(self):
        r=db.leer(db.muestra());self.assertTrue(r["qr"] and r["rd"] and r["ra"]);self.assertEqual(r["rcode"],0)
    def test_nombre(self): self.assertEqual(db.nombre_wire("a.example."),b"\x01a\x07example\x00")
    def test_etiqueta(self):
        with self.assertRaises(ValueError): db.nombre_wire("a"*64+".example")
    def test_invalido(self):
        with self.assertRaises(ValueError): db.nombre_wire("a..example")
    def test_doble_punto_final(self):
        with self.assertRaises(ValueError): db.nombre_wire("a.example..")
    def test_puntero(self):
        with self.assertRaises(ValueError): db.nombre_desde(b"\xc0\x00",0)
    def test_puntero_truncado(self):
        with self.assertRaises(ValueError): db.nombre_desde(b"\xc0",0)
    def test_truncado(self):
        with self.assertRaises(ValueError): db.leer(db.muestra()[:-1])
    def test_sobrante(self):
        with self.assertRaises(ValueError): db.leer(db.muestra()+b"x")
    def test_cache(self):
        t=[0];c=dc.Cache(lambda:t[0]);c.guardar(("a",1,1),"x",300)
        t[0]=299;self.assertEqual(c.consultar(("a",1,1)),("x",1))
        t[0]=300;self.assertIsNone(c.consultar(("a",1,1)))
    def test_ttl_cero(self):
        c=dc.Cache(lambda:0);c.guardar("a","x",0);self.assertIsNone(c.consultar("a"))
    def test_ttl_invalido(self):
        c=dc.Cache(lambda:0)
        with self.assertRaises(ValueError): c.guardar("a","x",-1)
    def test_capacidad(self):
        c=dc.Cache(lambda:0,1);c.guardar("a","x",5);c.guardar("b","y",10)
        self.assertIsNone(c.consultar("a"));self.assertEqual(c.consultar("b"),("y",10))


class DHCP(unittest.TestCase):
    def test_opciones(self): self.assertEqual(dh.opciones(dh.muestra_opciones())[51],3600)
    def test_mascara(self): self.assertEqual(dh.opciones(dh.muestra_opciones())[1],"255.255.255.192")
    def test_cookie(self):
        with self.assertRaises(ValueError): dh.opciones(b"1234\xff")
    def test_sin_end(self):
        with self.assertRaises(ValueError): dh.opciones(dh.muestra_opciones()[:-1])
    def test_truncada(self):
        with self.assertRaises(ValueError): dh.opciones(dh.COOKIE+b"\x35\x02\x05")
    def test_duplicada(self):
        with self.assertRaises(ValueError): dh.opciones(dh.COOKIE+bytes([53,1,5,53,1,5,255]))
    def test_bound(self): self.assertEqual(dh.estado(1799,3600),"BOUND")
    def test_renew(self): self.assertEqual(dh.estado(1800,3600),"RENEWING")
    def test_rebind(self): self.assertEqual(dh.estado(3150,3600),"REBINDING")
    def test_expira(self): self.assertEqual(dh.estado(3600,3600),"EXPIRADA")
    def test_timers(self):
        with self.assertRaises(ValueError): dh.estado(0,3600,3000,2000)


class HTTP(unittest.TestCase):
    def test_get(self):
        r=hl.consultar();self.assertEqual(r["status"],200);self.assertEqual(r["bytes_recibidos"],37)
    def test_head(self):
        r=hl.consultar("HEAD");self.assertEqual(r["longitud_declarada"],37);self.assertEqual(r["bytes_recibidos"],0)
    def test_404(self): self.assertEqual(hl.consultar("GET","/ausente")["status"],404)
    def test_405(self):
        r=hl.consultar("POST");self.assertEqual(r["status"],405);self.assertEqual(r["allow"],"GET, HEAD")
    def test_ambito(self):
        with self.assertRaises(ValueError): hl.consultar("GET","/otro")


class QUIC(unittest.TestCase):
    def test_un_byte(self): self.assertEqual(qu.codificar(63),b"\x3f")
    def test_dos(self): self.assertEqual(qu.codificar(64),b"\x40\x40")
    def test_limites(self):
        for n in (0,63,64,16383,16384,2**30-1,2**30,2**62-1):
            b=qu.codificar(n);self.assertEqual(qu.decodificar(b),(n,len(b)))
    def test_grande(self):
        with self.assertRaises(ValueError): qu.codificar(2**62)
    def test_negativo(self):
        with self.assertRaises(ValueError): qu.codificar(-1)
    def test_truncado(self):
        with self.assertRaises(ValueError): qu.decodificar(b"\x40")
    def test_offset(self): self.assertEqual(qu.decodificar(b"\x00\x40\x40",1),(64,3))
    def test_hol(self):
        h=qu.comparar(["B0","B1","A1","A0"]);self.assertEqual(h[1]["tcp"],[]);self.assertEqual(h[1]["streams"],["B0","B1"])
    def test_duplicado(self):
        with self.assertRaises(ValueError): qu.comparar(["A0","A0"])


class Latencia(unittest.TestCase):
    def test_fases(self): self.assertEqual(la.descomponer([0,18,48,78,158,178])["ttfb"],80)
    def test_reuso(self): self.assertEqual(la.descomponer([0,0,0,0,80,100],True)["total"],100)
    def test_orden(self):
        with self.assertRaises(ValueError): la.descomponer([0,5,4,6,7,8])
    def test_infinito(self):
        with self.assertRaises(ValueError): la.descomponer([0,1,2,3,4,float("inf")])


class PCAP(unittest.TestCase):
    def test_registros(self): self.assertEqual(len(pc.tramas()),13)
    def test_global(self):
        self.assertEqual(struct.unpack_from("<IHHIIII",pc.muestra()),(0xa1b2c3d4,2,4,0,0,65535,1))
    def test_largos(self):
        pos=24;b=pc.muestra()
        for f in pc.tramas():
            _,_,incl,orig=struct.unpack_from("<IIII",b,pos)
            self.assertEqual((incl,orig),(len(f),len(f)));pos+=16
            self.assertEqual(b[pos:pos+incl],f);pos+=incl
        self.assertEqual(pos,len(b))
    def test_checksum_vector(self):
        self.assertEqual(pc.checksum(bytes.fromhex("00 01 f2 03 f4 f5 f6 f7")),0x220d)
    def test_checksums(self):
        for f in pc.tramas():
            h=f[14:34];l=struct.unpack_from("!H",h,2)[0];seg=f[34:14+l]
            self.assertEqual(pc.checksum(h),0)
            self.assertEqual(pc.checksum(h[12:20]+struct.pack("!BBH",0,h[9],len(seg))+seg),0)
    def test_dns(self):
        q,r=pc.tramas()[:2]
        # 14 Ethernet + 20 IP + 8 UDP, acotar por longitud UDP, no padding.
        n=struct.unpack_from("!H",q,38)[0]
        self.assertFalse(db.leer(q[42:34+n])["qr"])
        n=struct.unpack_from("!H",r,38)[0]
        self.assertEqual(db.leer(r[42:34+n])["respuestas"][0]["valor"],"192.0.2.20")
    def test_http(self):
        f=pc.tramas()
        self.assertEqual(f[5][54:54+len(pc.REQ)],pc.REQ)
        self.assertEqual(f[7][54:54+len(pc.RESP)],pc.RESP)
    def test_seq_ack(self):
        t=[ts.cabecera(f[34:14+struct.unpack_from("!H",f,16)[0]]) for f in pc.tramas()[2:]]
        self.assertEqual(t[4]["ack"],1001+len(pc.REQ))
        self.assertEqual(t[-1]["ack"],1002+len(pc.REQ))
        self.assertEqual(t[-2]["ack"],5002+len(pc.RESP))


if __name__=="__main__": unittest.main()
