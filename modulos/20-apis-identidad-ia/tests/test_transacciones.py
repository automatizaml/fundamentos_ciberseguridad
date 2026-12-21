import sys,unittest,sqlite3
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
import concurrencia_refresh,autoridad_sqlite,aprobacion_sqlite
class Concurrencia(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.d=concurrencia_refresh.demo()
    def test_resultados(self):self.assertEqual(self.d["estados"],["REUSO","ROTADO"])
    def test_revocada(self):self.assertTrue(self.d["familia_revocada"])
    def test_sucesor(self):self.assertEqual(self.d["sucesor"],"INVALIDO")
    def test_dos_tokens(self):self.assertEqual(self.d["tokens"],2)
class AutoridadDB(unittest.TestCase):
    def test_otro(self):self.assertFalse(autoridad_sqlite.demo()["otro"])
    def test_firmado(self):self.assertFalse(autoridad_sqlite.demo()["firmado"])
    def test_permitido(self):self.assertTrue(autoridad_sqlite.demo()["permitido"])
    def test_version(self):self.assertFalse(autoridad_sqlite.demo()["version_antigua"])
    def test_baja(self):self.assertFalse(autoridad_sqlite.demo()["baja"])
    def test_estado(self):self.assertEqual(autoridad_sqlite.demo()["docs"],[["A",1,2,"A-v2"],["A",2,1,"A-final"],["B",1,1,"B-v1"]])
    def test_scope(self):
        c=autoridad_sqlite.db_aula()
        try:self.assertFalse(autoridad_sqlite.editar(c,"u1","A",1,1,1,"doc:read","no"))
        finally:c.close()
class AprobacionDB(unittest.TestCase):
    def test_args(self):self.assertFalse(aprobacion_sqlite.demo()["cambio"])
    def test_version(self):self.assertFalse(aprobacion_sqlite.demo()["version"])
    def test_permiso(self):self.assertFalse(aprobacion_sqlite.demo()["sin_permiso"])
    def test_bien(self):self.assertTrue(aprobacion_sqlite.demo()["bien"])
    def test_replay(self):self.assertFalse(aprobacion_sqlite.demo()["repetida"])
    def test_efectos(self):self.assertEqual(aprobacion_sqlite.demo()["efectos"],1)
    def test_rollback(self):
        c=aprobacion_sqlite.nueva()
        try:
            c.execute("CREATE TRIGGER bloquear BEFORE INSERT ON efectos BEGIN SELECT RAISE(ABORT,'fixture'); END;")
            with self.assertRaises(sqlite3.IntegrityError):aprobacion_sqlite.consumir(c,"p1","u1","A","revision",{"doc":1},1,1,True)
            self.assertEqual(c.execute("SELECT usado FROM aprobaciones").fetchone()[0],0)
        finally:c.close()
