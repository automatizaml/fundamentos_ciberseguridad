import json
import os
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "codigo"))
from procesos import hijo, limite, estado_propio
from permisos_posix import permite, observar
from dacl_modelo import ACE, autoriza
from eventos import parsear, resumir


class Procesos(unittest.TestCase):
    def test_exito(self):
        r = hijo(0)
        self.assertEqual(r["salida"], 0)
        self.assertEqual(r["padre"], os.getpid())
        self.assertEqual(r["ppid_hijo"], os.getpid())
        self.assertNotEqual(r["hijo"], r["padre"])

    def test_error(self):
        self.assertEqual(hijo(7)["salida"], 7)

    def test_parametro(self):
        with self.assertRaises(ValueError):
            hijo(99)

    def test_timeout(self):
        self.assertTrue(limite())

    def test_estado(self):
        self.assertIn("disponible", estado_propio())


class Posix(unittest.TestCase):
    def test_propietario(self):
        self.assertTrue(permite(0o640, 1000, 2000, 1000, {2000}, "w"))

    def test_grupo(self):
        self.assertTrue(permite(0o640, 1000, 2000, 1001, {2000}, "r"))
        self.assertFalse(permite(0o640, 1000, 2000, 1001, {2000}, "w"))

    def test_otros(self):
        self.assertFalse(permite(0o640, 1000, 2000, 1002, {3000}, "r"))

    def test_no_acumula(self):
        self.assertFalse(permite(0o047, 1000, 2000, 1000, {2000}, "r"))

    def test_root_fuera_del_modelo(self):
        with self.assertRaises(ValueError):
            permite(0o640, 1000, 2000, 0, set(), "r")

    def test_modo_invalido(self):
        with self.assertRaises(ValueError):
            permite(0o1777, 1000, 2000, 1001, {2000}, "r")

    @unittest.skipUnless(os.name == "posix", "requiere POSIX")
    def test_metadatos(self):
        r = observar()
        self.assertEqual(r["inicial"], "0o640")
        self.assertEqual(r["final"], "0o600")


class Dacl(unittest.TestCase):
    def setUp(self):
        self.sujetos = {"Ana", "Lectores"}
        self.permitir = ACE("Lectores", "permitir", frozenset({"leer", "escribir"}))
        self.denegar = ACE("Ana", "denegar", frozenset({"escribir"}))

    def test_lectura(self):
        self.assertTrue(autoriza(self.sujetos, {"leer"}, [self.denegar, self.permitir]))

    def test_denegacion(self):
        self.assertFalse(autoriza(self.sujetos, {"escribir"}, [self.denegar, self.permitir]))

    def test_solicitud_multiple(self):
        self.assertFalse(autoriza(self.sujetos, {"leer", "escribir"}, [self.denegar, self.permitir]))

    def test_faltante(self):
        self.assertFalse(autoriza(self.sujetos, {"borrar"}, [self.permitir]))

    def test_orden(self):
        self.assertTrue(autoriza(self.sujetos, {"escribir"}, [self.permitir, self.denegar]))

    def test_nula_vacia(self):
        self.assertTrue(autoriza(self.sujetos, {"leer"}, None))
        self.assertFalse(autoriza(self.sujetos, {"leer"}, []))

    def test_otra_identidad(self):
        self.assertFalse(autoriza({"Luis"}, {"leer"}, [self.permitir]))

    def test_derecho_invalido(self):
        with self.assertRaises(ValueError):
            autoriza(self.sujetos, {"administrar"}, [])

    def test_ace_invalida(self):
        with self.assertRaises(ValueError):
            autoriza(self.sujetos, {"leer"}, [ACE("Ana", "otro", frozenset({"leer"}))])


class Eventos(unittest.TestCase):
    def setUp(self):
        self.d = {"utc": "2026-01-01T00:00:00Z", "servicio": "backup-demo",
                  "evento": "verificacion", "estado": "error"}

    def test_valido(self):
        self.assertEqual(parsear(json.dumps(self.d)), self.d)

    def test_fecha_sin_zona(self):
        self.d["utc"] = "2026-01-01T00:00:00"
        with self.assertRaises(ValueError):
            parsear(json.dumps(self.d))

    def test_campo_extra(self):
        self.d["extra"] = "x"
        with self.assertRaises(ValueError):
            parsear(json.dumps(self.d))

    def test_estado_invalido(self):
        self.d["estado"] = "desconocido"
        with self.assertRaises(ValueError):
            parsear(json.dumps(self.d))

    def test_resumen(self):
        r = resumir([json.dumps(self.d), "inválido", json.dumps({**self.d, "estado": "ok"})])
        self.assertEqual(r, {"totales": {"backup-demo": 2}, "errores": {"backup-demo": 1}, "lineas_rechazadas": [2]})

    def test_dataset(self):
        p = Path(__file__).resolve().parents[1] / "datos" / "eventos.jsonl"
        r = resumir(p.read_text(encoding="utf-8").splitlines())
        self.assertEqual(r["totales"], {"backup-demo": 3, "portal-demo": 2})
        self.assertEqual(r["lineas_rechazadas"], [6])


if __name__ == "__main__":
    unittest.main()
