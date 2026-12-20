import struct
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"codigo"))
from direccionamiento import describir, en_prefijo, solapamientos
from ethernet import cabecera
from vecinos import revisar, REFERENCIA, OBSERVACIONES
from vlan_modelo import reenviar
from tramas_pcap import muestra, ipv4, ipv6, arp, checksum
from lectura_pcap import leer, analizar_trama
from loopback_udp import observar, MENSAJE


class Direccionamiento(unittest.TestCase):
    def test_ipv4(self):
        r = describir("192.0.2.77/26")
        self.assertEqual((r["red"], r["total"], r["mascara"], r["ultima"], r["hosts_convencionales"]),
                         ("192.0.2.64/26",64,"255.255.255.192","192.0.2.127",62))

    def test_ipv6(self):
        r = describir("2001:db8:5:10::25/64")
        self.assertEqual(r["total"], 2**64)
        self.assertEqual(r["red"], "2001:db8:5:10::/64")

    def test_31_32(self):
        for x in (31,32):
            self.assertIsNone(describir(f"192.0.2.10/{x}")["hosts_convencionales"])

    def test_mismo_fuera(self):
        self.assertTrue(en_prefijo("192.0.2.77/26","192.0.2.100"))
        self.assertFalse(en_prefijo("192.0.2.77/26","192.0.2.128"))

    def test_familias(self):
        with self.assertRaises(ValueError): en_prefijo("192.0.2.77/26","2001:db8::1")

    def test_prefijo(self):
        with self.assertRaises(ValueError): describir("192.0.2.77/33")

    def test_estricto(self):
        with self.assertRaises(ValueError): solapamientos(["192.0.2.77/26"])

    def test_solapamientos(self):
        self.assertEqual(solapamientos(["192.0.2.0/25","192.0.2.64/26","198.51.100.0/24"]),
                         [("192.0.2.0/25","192.0.2.64/26")])

    def test_ipv6_solapa(self):
        self.assertEqual(len(solapamientos(["2001:db8:5::/48","2001:db8:5:10::/64"])),1)


class Ethernet(unittest.TestCase):
    def test_sin_tag(self):
        r = cabecera(arp(1))
        self.assertEqual((r["protocolo"], r["vid"],r["offset_carga"]),("ARP",None,14))

    def test_tag(self):
        r = cabecera(ipv4())
        self.assertEqual((r["protocolo"],r["vid"],r["offset_carga"]),("IPv4",10,18))

    def test_pcp_dei(self):
        b=bytearray(ipv4())
        struct.pack_into("!H",b,14,(5<<13)|(1<<12)|20)
        r=cabecera(bytes(b))
        self.assertEqual((r["pcp"],r["dei"],r["vid"]),(5,1,20))

    def test_cabecera_truncada(self):
        with self.assertRaises(ValueError): cabecera(b"\x00"*13)

    def test_tag_truncado(self):
        with self.assertRaises(ValueError): cabecera(ipv4()[:16])

    def test_reservado(self):
        b=bytearray(ipv4())
        struct.pack_into("!H",b,14,4095)
        with self.assertRaises(ValueError): cabecera(bytes(b))


class Vecinos(unittest.TestCase):
    def test_tipos(self):
        self.assertEqual([r["estado"] for r in revisar(REFERENCIA, OBSERVACIONES)],
                         ["coincide","revisar_cambio","sin_referencia"])

    def test_distinto_ambito(self):
        v,a,m=REFERENCIA[0]
        self.assertEqual(revisar([REFERENCIA[0]],[(20,a,m)])[0]["estado"],"sin_referencia")

    def test_referencia_duplicada(self):
        with self.assertRaises(ValueError): revisar([REFERENCIA[0]]*2, OBSERVACIONES)

    def test_mac_invalida(self):
        with self.assertRaises(ValueError): revisar(REFERENCIA,[(10,"192.0.2.1","x")])

    def test_vlan_invalida(self):
        with self.assertRaises(ValueError): revisar(REFERENCIA,[(0,"192.0.2.1","02:00:00:00:00:01")])


class Vlan(unittest.TestCase):
    def test_unicast(self):
        self.assertEqual(reenviar("p1",None,"portal")["salidas"],[{"puerto":"p2","vid":None}])

    def test_difusion10(self):
        self.assertEqual(reenviar("p1",None,"difusion")["salidas"],
                         [{"puerto":"p2","vid":None},{"puerto":"p4","vid":10}])

    def test_difusion20(self):
        self.assertEqual(reenviar("p3",None,"difusion")["salidas"],[{"puerto":"p4","vid":20}])

    def test_troncal_hacia_acceso(self):
        self.assertEqual(reenviar("p4",20,"datos")["salidas"],[{"puerto":"p3","vid":None}])

    def test_troncal_no_permitido(self):
        self.assertEqual(reenviar("p4",30,"portal")["estado"],"rechazado")

    def test_tag_en_acceso(self):
        self.assertEqual(reenviar("p1",10,"portal")["estado"],"rechazado")

    def test_troncal_sin_tag(self):
        self.assertEqual(reenviar("p4",None,"portal")["estado"],"rechazado")


class Pcap(unittest.TestCase):
    def test_checksum_conocido(self):
        self.assertEqual(checksum(bytes.fromhex("0001f203f4f5f6f7")),0x220d)

    def test_muestra(self):
        r=leer(muestra())
        self.assertEqual(len(r),4)
        self.assertEqual([x["protocolo"] for x in r],["ARP","ARP","IPv4","IPv6"])
        self.assertEqual([x["bytes_capturados"] for x in r],[60,60,64,70])

    def test_arp(self):
        self.assertEqual((analizar_trama(arp(1))["operacion_arp"],analizar_trama(arp(2))["operacion_arp"]),(1,2))

    def test_ipv4(self):
        r=analizar_trama(ipv4())
        self.assertEqual((r["checksum_ipv4"],r["checksum_udp"],r["vid"],r["longitud_udp"]),
                         ("valido","valido",10,16))

    def test_ipv6(self):
        r=analizar_trama(ipv6())
        self.assertEqual((r["checksum_udp"],r["hop_limit"],r["ip_destino"]),("valido",64,"2001:db8:5::11"))

    def test_carga_corrupta_solo_en_memoria(self):
        b=bytearray(ipv4())
        b[18+20+8] ^= 1
        r=analizar_trama(bytes(b))
        self.assertEqual(r["checksum_ipv4"],"valido")
        self.assertEqual(r["checksum_udp"],"invalido")

    def test_truncado(self):
        with self.assertRaises(ValueError): leer(muestra()[:-1])

    def test_magic(self):
        with self.assertRaises(ValueError): leer(b"\x00" + muestra()[1:])

    def test_linktype(self):
        b=bytearray(muestra())
        struct.pack_into("<I",b,20,101)
        with self.assertRaises(ValueError): leer(bytes(b))

    def test_longitud_registro(self):
        b=bytearray(muestra())
        struct.pack_into("<I",b,32,5000)
        with self.assertRaises(ValueError): leer(bytes(b))

    def test_arp_truncado(self):
        with self.assertRaises(ValueError): analizar_trama(arp(1)[:20])

    def test_longitud_ipv4(self):
        b=bytearray(ipv4())
        struct.pack_into("!H",b,20,999)
        with self.assertRaises(ValueError): analizar_trama(bytes(b))

    def test_fragmentacion(self):
        b=bytearray(ipv4())
        struct.pack_into("!H",b,24,0x2000)
        with self.assertRaises(ValueError): analizar_trama(bytes(b))

    def test_longitud_udp(self):
        b=bytearray(ipv6())
        struct.pack_into("!H",b,14+40+4,999)
        with self.assertRaises(ValueError): analizar_trama(bytes(b))


class Loopback(unittest.TestCase):
    def test_datagrama_propio(self):
        r=observar()
        self.assertEqual(r["origen"][0],"127.0.0.1")
        self.assertEqual(r["destino"][0],"127.0.0.1")
        self.assertNotEqual(r["origen"][1],r["destino"][1])
        self.assertEqual(r["bytes"],len(MENSAJE))
        self.assertTrue(r["coincide"])
