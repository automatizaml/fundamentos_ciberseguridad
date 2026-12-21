import unittest,sys,tempfile,json
from pathlib import Path
from decimal import Decimal as D
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
from cvss40 import V,analizar
import cvss40_puntuacion as sc
from cvss40_validacion import FIXTURE

class CVSS40PuntuacionTest(unittest.TestCase):
    def setUp(self):
        # Tabla mínima INVENTADA para probar aritmética, no puntuaciones oficiales.
        # Clase del ejemplo 001211, con un único vecino útil EQ3+EQ6.
        self.t=sc.Tablas({"001211":D(8),"002211":D(4)},{
           "eq1":{"0":["AV:N/PR:N/UI:N/"]},
           "eq2":{"0":["AC:L/AT:N/"]},
           "eq3":{"1":{"1":["VC:H/VI:L/VA:L/CR:M/IR:H/AR:H/"]}},
           "eq4":{"2":["SC:L/SI:L/SA:L/"]},
           "eq5":{"1":["E:P/"]}},
           {"eq1":{"0":1},"eq2":{"0":1},"eq3eq6":{"1":{"1":8}},"eq4":{"2":4},"eq5":{"1":1}})
        self.x=V+"/E:P/CR:M"
    def test_pasos(self):self.assertEqual(sc.calcular(self.x,self.t)["grupos"][2]["distancia_pasos"],1)
    def test_profundidad(self):self.assertEqual(sc.calcular(self.x,self.t)["grupos"][2]["profundidad_pasos"],8)
    def test_reduccion(self):self.assertEqual(sc.calcular(self.x,self.t)["grupos"][2]["reduccion"],D(".5"))
    def test_vecino_inexistente(self):self.assertIsNone(sc.calcular(self.x,self.t)["grupos"][3]["reduccion"])
    def test_promedio(self):self.assertEqual(sc.calcular(self.x,self.t)["promedio"],D(".5"))
    def test_score_simulado(self):self.assertEqual(sc.calcular(self.x,self.t)["score"],D("7.5"))
    def test_sin_impactos(self):self.assertEqual(sc.calcular(V.replace("VC:H/VI:L","VC:N/VI:N"),sc.Tablas({}, {}, {}))["score"],D("0.0"))
    def test_cero_impactos_mod(self):self.assertEqual(sc.calcular(V+"/MVC:N/MVI:N",sc.Tablas({}, {}, {}))["score"],D("0.0"))
    def test_cruce_eq36(self):self.assertEqual(sc.vecinos("000000")[2],("000001","001000"))
    def test_eq36_final(self):self.assertEqual(sc.vecinos("002201")[2],())
    def test_eq36_10(self):self.assertEqual(sc.vecinos("001200")[2],("001201",))
    def test_maximo_dominante(self):
        a={"AV":"A","PR":"N","UI":"N"}
        d,h=sc.distancia(("AV","PR","UI"),a,["AV:N/PR:L/UI:N/","AV:A/PR:N/UI:N/"])
        self.assertEqual((d,h["AV"]),(0,"A"))
    def test_maximo_no_dominante(self):
        with self.assertRaises(ValueError):sc.distancia(("AV",),{"AV":"N"},["AV:P/"])
    def test_binario_empate(self):self.assertEqual(sc.redondear_binario_positivo(85.5),86)
    def test_binario_cerca(self):self.assertEqual(sc.redondear_binario_positivo(85.49999999999999),85)
    def test_orden_suma(self):self.assertEqual(sc.suma_secuencial([1e16,1,-1e16]),0)
    def test_hash_rechazado(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"tabla.js";p.write_text('obj = {"x": 1}')
            with self.assertRaises(ValueError):sc.leer_literal(p,"obj","0"*40)
    def test_literal(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"tabla.js";p.write_bytes(b'// ejemplo\nobj = {1: 5.5,}\n')
            self.assertEqual(sc.leer_literal(p,"obj",sc.git_blob(p.read_bytes())),{"1":D("5.5")})
    def test_literal_no_instrucciones(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"tabla.js";p.write_bytes(b'obj = {1: funcion()}')
            with self.assertRaises(ValueError):sc.leer_literal(p,"obj",sc.git_blob(p.read_bytes()))
    def test_literal_duplicado(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"tabla.js";p.write_bytes(b'obj = {"x":1,"x":2}')
            with self.assertRaises(ValueError):sc.leer_literal(p,"obj",sc.git_blob(p.read_bytes()))
    def test_fixture_macro(self):
        for row in json.loads(FIXTURE.read_text())["casos"]:
            with self.subTest(id=row["id"]):self.assertEqual(analizar(row["vector"])["macro"],row["macro"])
    def test_fixture_rango(self):
        for row in json.loads(FIXTURE.read_text())["casos"]:
            v=D(row["score"]);self.assertTrue(0<=v<=10);self.assertEqual(v*10,(v*10).to_integral_value())
if __name__=="__main__":unittest.main()
