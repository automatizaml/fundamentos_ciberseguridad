import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
from demo import FIXTURES,FUNCIONES
import privacidad as p, regulacion as r, evidencia as e

class Casos(unittest.TestCase):
    pass

def prueba(fn,args,expected):
    def test(self): self.assertEqual(fn(*args),expected)
    return test

for lab, data in FIXTURES.items():
    for i,c in enumerate(data["casos"],1):
        setattr(Casos,"test_"+lab.replace("-","_")+f"_{i:02}",prueba(FUNCIONES[data["funcion"]],c["argumentos"],c["esperado"]))

class Bordes(unittest.TestCase):
    def test_reloj_sin_zona(self):
        with self.assertRaises(ValueError): r.instante("2026-12-26T10:00:00")
    def test_reloj_dst_horas(self):
        # Diferencia en UTC, no suma de horas naïve.
        x=r.relojes("2027-09-04T23:30:00-04:00",None,False,False)
        self.assertEqual((r.instante(x["alerta_limite"])-r.instante("2027-09-04T23:30:00-04:00")).total_seconds(),10800)
    def test_hmac_dominio(self):
        self.assertNotEqual(p.seudonimo("A","BC","LAB"),p.seudonimo("AB","C","LAB"))
    def test_umbral_invalido(self):
        with self.assertRaises(ValueError): p.agregacion([],1)
    def test_cadena_ancla_distinta(self):
        a,root=e.cadena([{"x":1}]); b,root2=e.cadena([{"x":2}])
        self.assertNotEqual(root,root2); self.assertFalse(e.custodia([{"x":2}],b,root))
    def test_sql_filtro_literal(self):
        self.assertEqual(p.exportacion("A' OR 1=1","S1",True,["id"]),[])
    def test_reloj_gestion(self):
        x=r.relojes("2026-12-26T10:00:00-03:00",None,True,True,"2027-01-15T10:00:00-03:00")
        self.assertEqual(x["fecha_final_tras_gestion_referencia"],"2027-01-30")
if __name__=="__main__": unittest.main()
