from pathlib import Path
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
import api_aula,integrador
class ASGI(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.r=api_aula.ejemplo()
    def test_estados(self):self.assertEqual(self.r["estados"],[200,404,403,403,422,422,413,200,200,200,200,200,200,400])
    def test_propio(self):self.assertEqual(self.r["antes"]["titulo"],"Contrato A")
    def test_intacto(self):self.assertTrue(self.r["intacto"])
    def test_despues(self):self.assertEqual(self.r["despues"]["titulo"],"Informe <Q1> & cierre")
    def test_b(self):self.assertEqual(self.r["B"]["titulo"],"Contrato B")
    def test_dto(self):self.assertEqual(self.r["dto"],["estado","id","titulo"])
    def test_headers(self):self.assertTrue(self.r["headers"])
    def test_descarga(self):self.assertTrue(self.r["descarga_attachment"])
    def test_preflight(self):self.assertTrue(self.r["cors"])
    def test_preflight_ajeno(self):self.assertTrue(self.r["cors_ajeno"])
class Integrador(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.r=integrador.ejecutar()
    def test_pasa(self):self.assertEqual(self.r["locales_pasan"],14)
    def test_total(self):self.assertEqual(self.r["total"],20)
    def test_gate(self):self.assertEqual(self.r["gate"],"PENDIENTE")
    def test_navegador(self):self.assertEqual(self.r["controles"]["navegador_csp"],"NO_EJECUTADO")
    def test_egreso(self):self.assertEqual(self.r["controles"]["egreso_dns_tls_real"],"NO_EJECUTADO")
class Instantaneas(unittest.TestCase):
    def test_documentos(self):
        import json
        from dataclasses import asdict
        import acceso
        p=Path(__file__).resolve().parents[1]/"fixtures/documentos.json"
        valor=json.loads(json.dumps([asdict(d) for _,d in sorted(acceso.DOCS.items())]))
        self.assertEqual(valor,json.loads(p.read_text()))
    def test_asgi(self):
        import json
        p=Path(__file__).resolve().parents[1]/"fixtures/asgi.json"
        self.assertEqual(api_aula.ejemplo(),json.loads(p.read_text()))
    def test_integrador(self):
        import json
        p=Path(__file__).resolve().parents[1]/"fixtures/controles.json"
        self.assertEqual(integrador.ejecutar(),json.loads(p.read_text()))
