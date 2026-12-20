"""Pruebas de aritmética y modelos de juguete; no certificación criptográfica."""
import sys,unittest
from pathlib import Path
from math import gcd,isqrt,log2
from fractions import Fraction as F
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
import bits as b
import modular as m
import primos as p
import grupos as g
import gf256 as gf
import probabilidad as pr
import entropia as en
import azar as az
import colisiones as co
import curva as ec
import puente_clasico as pc
import polinomios as pol

class Bits(unittest.TestCase):
    def test_big(self):self.assertEqual(b.empaquetar(0x1234,2),b'\x12\x34')
    def test_little(self):self.assertEqual(b.empaquetar(0x1234,2,"little"),b'\x34\x12')
    def test_ancho(self):self.assertEqual(b.empaquetar(1,2),b'\0\1')
    def test_roundtrip(self):
        for n,w,e in product(range(256),(1,2,4),("big","little")):
            self.assertEqual(b.desempaquetar(b.empaquetar(n,w,e),e),n)
    def test_desborde(self):
        with self.assertRaises(ValueError):b.empaquetar(256,1)
    def test_negativo(self):
        with self.assertRaises(ValueError):b.empaquetar(-1,1)
    def test_empty(self):
        with self.assertRaises(ValueError):b.desempaquetar(b'')
    def test_xor(self):self.assertEqual(b.xor(b'\xa5',b'\x3c'),b'\x99')
    def test_xor_inversa(self):
        a=b'ABC';c=b'XYZ';self.assertEqual(b.xor(b.xor(a,c),c),a)
    def test_distinta_longitud(self):
        with self.assertRaises(ValueError):b.xor(b'AB',b'A')
    def test_rotacion(self):self.assertEqual(b.rotar_izq(0x91,1),0x23)
    def test_rotacion_ciclo(self):self.assertEqual(b.rotar_izq(91,8),91)
    def test_validacion(self):
        with self.assertRaises(ValueError):b.rotar_izq(256,1)

class Modular(unittest.TestCase):
    def test_bezout(self):
        for a,c in product(range(-15,16),repeat=2):
            if a==c==0:continue
            d,u,v=m.egcd(a,c)
            self.assertEqual(d,gcd(a,c));self.assertEqual(u*a+v*c,d)
    def test_bezout_valor(self):self.assertEqual(m.egcd(240,46),(2,-9,47))
    def test_cero(self):
        with self.assertRaises(ValueError):m.egcd(0,0)
    def test_inv(self):self.assertEqual(m.inverso(17,3120),2753)
    def test_inv_propiedad(self):
        for a,n in product(range(-20,21),range(2,30)):
            if gcd(a,n)==1:self.assertEqual(a*m.inverso(a,n)%n,1)
    def test_no_inv(self):
        with self.assertRaises(ValueError):m.inverso(6,15)
    def test_inv_negativo(self):self.assertEqual(m.inverso(-3,11),7)
    def test_pow(self):
        for a,e,n in product(range(-4,5),range(15),range(2,17)):
            self.assertEqual(m.potencia(a,e,n),pow(a,e,n))
    def test_pow_cero(self):self.assertEqual(m.potencia(0,0,19),1)
    def test_exponente_neg(self):
        with self.assertRaises(ValueError):m.potencia(2,-1,7)
    def test_crt(self):self.assertEqual(m.crt(2,3,3,5),(8,15))
    def test_crt_propiedad(self):
        for a,c in product(range(7),range(11)):
            x,n=m.crt(a,7,c,11);self.assertEqual((x%7,x%11,n),(a,c,77))
    def test_crt_no_coprimos(self):
        with self.assertRaises(ValueError):m.crt(1,6,3,9)
    def test_modulo_uno(self):
        with self.assertRaises(ValueError):m.inverso(3,1)

class Primos(unittest.TestCase):
    def test_division(self):self.assertTrue(p.por_division(97))
    def test_49(self):self.assertFalse(p.por_division(49))
    def test_pequenos(self):
        self.assertEqual([p.es_primo(x) for x in (0,1,2,3,4,5,9)],[False,False,True,True,False,True,False])
    def test_intervalo(self):
        for n in range(10000):self.assertEqual(p.es_primo(n),p.por_division(n),n)
    def test_carmichael(self):self.assertFalse(p.es_primo(561))
    def test_pseudoprimo(self):self.assertTrue(p.pasa_base(2047,2))
    def test_no_concluye(self):self.assertFalse(p.es_primo(2047))
    def test_grande(self):self.assertTrue(p.es_primo(4294967291))
    def test_frontera(self):self.assertFalse(p.es_primo(2**32-1))
    def test_fuera(self):
        with self.assertRaises(ValueError):p.es_primo(2**32)
    def test_base(self):
        with self.assertRaises(ValueError):p.pasa_base(17,16)

class Grupos(unittest.TestCase):
    def test_unidades(self):self.assertEqual(g.unidades(15),(1,2,4,7,8,11,13,14))
    def test_orden(self):self.assertEqual(g.orden(4,17),4)
    def test_identidad(self):self.assertEqual(g.orden(1,17),1)
    def test_no_unidad(self):
        with self.assertRaises(ValueError):g.orden(3,15)
    def test_gen(self):self.assertEqual(g.generadores(17),(3,5,6,7,10,11,12,14))
    def test_no_ciclico(self):self.assertEqual(g.generadores(8),())
    def test_lagrange(self):
        for n in range(2,100):
            for a in g.unidades(n):
                self.assertEqual(len(g.unidades(n))%g.orden(a,n),0)
    def test_limite(self):
        with self.assertRaises(ValueError):g.unidades(257)
    def test_orbita(self):self.assertEqual(g.orbita(4,17),(1,4,16,13))

class GF(unittest.TestCase):
    def test_vector(self):self.assertEqual(gf.mul(0x57,0x83),0xc1)
    def test_suma(self):self.assertEqual(gf.suma(0x57,0x83),0xd4)
    def test_reduccion(self):self.assertEqual(gf.mul(0x80,2),0x1b)
    def test_neutros(self):
        for x in range(256):
            self.assertEqual(gf.mul(x,0),0);self.assertEqual(gf.mul(x,1),x)
    def test_inverso_vector(self):self.assertEqual(gf.inverso(0x53),0xca)
    def test_inversos_todos(self):
        for x in range(1,256):self.assertEqual(gf.mul(x,gf.inverso(x)),1)
    def test_cero(self):
        with self.assertRaises(ValueError):gf.inverso(0)
    def test_distributiva(self):
        for a,c,d in product((0,1,2,0x53,0xff),repeat=3):
            self.assertEqual(gf.mul(a,gf.suma(c,d)),gf.suma(gf.mul(a,c),gf.mul(a,d)))
    def test_fuera(self):
        with self.assertRaises(ValueError):gf.mul(256,1)
    def test_orden(self):
        for x in range(1,256):self.assertEqual(gf.potencia(x,255),1)

class Probabilidad(unittest.TestCase):
    def test_espacio(self):self.assertEqual(pr.espacio(10,6),10**6)
    def test_vacio(self):self.assertEqual(pr.espacio(10,0),1)
    def test_binomial(self):self.assertEqual(pr.binomial(4,2,F(1,2)),F(3,8))
    def test_normalizacion(self):
        for n in range(12):self.assertEqual(sum(pr.binomial(n,k,F(2,5)) for k in range(n+1)),1)
    def test_cero(self):self.assertEqual(pr.binomial(5,0,0),1)
    def test_uno(self):self.assertEqual(pr.binomial(5,5,1),1)
    def test_al_menos(self):self.assertEqual(pr.al_menos_uno(3,F(1,10)),F(271,1000))
    def test_bayes(self):self.assertEqual(pr.bayes(F(1,100),F(99,100),F(5,100)),F(1,6))
    def test_evento_imposible(self):
        with self.assertRaises(ValueError):pr.bayes(F(1,2),0,0)
    def test_p_fuera(self):
        with self.assertRaises(ValueError):pr.binomial(5,1,F(6,5))
    def test_float(self):
        with self.assertRaises(ValueError):pr.al_menos_uno(2,0.1)

class Entropia(unittest.TestCase):
    def test_uniforme(self):self.assertEqual(en.medidas([1,1,1,1])["shannon"],2)
    def test_uniforme_min(self):self.assertEqual(en.medidas([1,1,1,1])["min"],2)
    def test_sesgo(self):self.assertAlmostEqual(en.medidas([7,1,1,1])["shannon"],1.3567796494470397)
    def test_min_sesgo(self):self.assertAlmostEqual(en.medidas([7,1,1,1])["min"],-log2(.7))
    def test_pmax(self):self.assertEqual(en.medidas([7,1,1,1])["pmax"],F(7,10))
    def test_determinista(self):self.assertEqual(en.medidas([0,8,0])["min"],0)
    def test_escala(self):self.assertEqual(en.medidas([7,1,1,1]),en.medidas([70,10,10,10]))
    def test_empirica(self):self.assertEqual(en.empirica(b'ABABABAB')["shannon"],1)
    def test_vacio(self):
        with self.assertRaises(ValueError):en.empirica(b'')
    def test_neg(self):
        with self.assertRaises(ValueError):en.medidas([1,-1])
    def test_no_masa(self):
        with self.assertRaises(ValueError):en.medidas([0,0])

class Azar(unittest.TestCase):
    def test_sesgo(self):self.assertEqual(az.conteos(3,6)[0],{0:2,1:2,2:1,3:1,4:1,5:1})
    def test_rechazo(self):self.assertEqual(az.conteos(3,6)[1],dict.fromkeys(range(6),1))
    def test_descarta(self):self.assertEqual(az.conteos(3,6)[2],2)
    def test_divisible(self):self.assertEqual(az.conteos(8,16)[2],0)
    def test_igualdad(self):
        for n in range(1,65):
            d,r,x=az.conteos(6,n)
            self.assertEqual(sum(d.values()),64);self.assertEqual(sum(r.values())+x,64);self.assertEqual(len(set(r.values())),1)
    def test_semilla(self):self.assertEqual(az.simulacion(42),az.simulacion(42))
    def test_rango(self):self.assertTrue(all(0<=x<6 for x in az.simulacion(77,100)))
    def test_api(self):self.assertEqual(az.api_sistema(),(16,True))
    def test_limite(self):
        with self.assertRaises(ValueError):az.conteos(3,9)
    def test_tipo(self):
        with self.assertRaises(ValueError):az.simulacion(42,8.0)

class Colisiones(unittest.TestCase):
    def test_cumple(self):self.assertAlmostEqual(float(co.exacta(365,23)),0.5072972343239854)
    def test_cero(self):self.assertEqual(co.exacta(365,0),0)
    def test_uno(self):self.assertEqual(co.exacta(365,1),0)
    def test_dos(self):self.assertEqual(co.exacta(8,2),F(1,8))
    def test_mas(self):self.assertEqual(co.exacta(4,5),1)
    def test_aprox(self):self.assertAlmostEqual(co.aproximada(32,10000),.011572881057089044)
    def test_aprox_compara(self):self.assertLess(abs(co.aproximada(16,100)-float(co.exacta(65536,100))),.0001)
    def test_estabilidad(self):self.assertGreater(co.aproximada(256,2),0)
    def test_bits(self):self.assertEqual(co.exponente_espacio(1024),10)
    def test_fuera(self):
        with self.assertRaises(ValueError):co.exacta(0,5)

class Curva(unittest.TestCase):
    def test_valido(self):self.assertTrue(ec.valido(ec.G))
    def test_no_valido(self):self.assertFalse(ec.valido((1,1)))
    def test_doblar(self):self.assertEqual(ec.suma(ec.G,ec.G),(6,3))
    def test_triple(self):self.assertEqual(ec.escalar(3,ec.G),(10,6))
    def test_identidad(self):self.assertEqual(ec.suma(ec.G,None),ec.G)
    def test_opuesto(self):self.assertIsNone(ec.suma(ec.G,ec.opuesto(ec.G)))
    def test_orden(self):self.assertIsNone(ec.escalar(19,ec.G))
    def test_18_no_infinito(self):self.assertIsNotNone(ec.escalar(18,ec.G))
    def test_cierre(self):
        for k in range(19):self.assertTrue(ec.valido(ec.escalar(k,ec.G)))
    def test_asociativa(self):
        pts=[ec.escalar(k,ec.G) for k in range(19)]
        for a,c,d in product(pts,repeat=3):self.assertEqual(ec.suma(ec.suma(a,c),d),ec.suma(a,ec.suma(c,d)))
    def test_escalar_aditivo(self):
        for a,c in product(range(19),repeat=2):self.assertEqual(ec.escalar(a+c,ec.G),ec.suma(ec.escalar(a,ec.G),ec.escalar(c,ec.G)))
    def test_invalido(self):
        with self.assertRaises(ValueError):ec.suma((1,1),ec.G)

class Puente(unittest.TestCase):
    def test_rsa_vector(self):self.assertEqual(pc.rsa_identidad(7),(13,7))
    def test_todos_residuos(self):
        for a in range(55):self.assertEqual(pc.rsa_identidad(a)[1],a)
    def test_no_coprimo(self):self.assertEqual(pc.rsa_identidad(5)[1],5)
    def test_limite(self):
        with self.assertRaises(ValueError):pc.rsa_identidad(55)
    def test_dh(self):self.assertEqual(pc.dh_identidad(),(8,19,2,2))

class Polinomios(unittest.TestCase):
    def test_producto(self):self.assertEqual(pol.mul((1,2,0,0),(3,1,0,0)),(3,7,2,0))
    def test_x4(self):self.assertEqual(pol.mul((0,0,0,1),(0,1,0,0)),(16,0,0,0))
    def test_suma(self):self.assertEqual(pol.suma((16,1,0,0),(1,-2,0,0)),(0,16,0,0))
    def test_neutro(self):self.assertEqual(pol.mul((1,2,3,4),(1,0,0,0)),(1,2,3,4))
    def test_cero(self):self.assertEqual(pol.mul((1,2,3,4),(0,0,0,0)),(0,0,0,0))
    def test_distribuye(self):
        a=(1,2,3,4);c=(4,3,2,1);d=(0,1,2,3)
        self.assertEqual(pol.mul(a,pol.suma(c,d)),pol.suma(pol.mul(a,c),pol.mul(a,d)))
    def test_conmutativa(self):self.assertEqual(pol.mul((1,2,3,4),(7,8,9,10)),pol.mul((7,8,9,10),(1,2,3,4)))
    def test_ruido(self):self.assertEqual(pol.ruido_demo()[2],(1,0,16,0))
    def test_longitud(self):
        with self.assertRaises(ValueError):pol.mul((1,2),(1,0,0,0))

if __name__=="__main__":unittest.main()
