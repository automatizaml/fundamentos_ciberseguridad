import io
from contextlib import redirect_stdout, redirect_stderr
import json
from pathlib import Path
import socket
import struct
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "codigo"))
from inventario import validar, evaluar, EJEMPLO
from lector_logs import registro, resumen, leer_muestra, MAX_LINEA
from csv_json import convertir, leer_fixture
from integridad import manifiesto, comparar, huella
from mensajes import demostracion, recibir, enviar, MAX
from analizador import main


class Inventario(unittest.TestCase):
    def test_ejemplo(self):
        self.assertEqual(evaluar(EJEMPLO), {"total": 3, "revisar": ["AS-001"]})

    def test_duplicado(self):
        with self.assertRaises(ValueError): evaluar([EJEMPLO[0], EJEMPLO[0]])

    def test_booleano_no_es_entero(self):
        with self.assertRaises(ValueError): validar({**EJEMPLO[0], "criticidad": True})

    def test_tipo_invalido(self):
        with self.assertRaises(ValueError): validar({**EJEMPLO[0], "tipo": []})

    def test_id(self):
        with self.assertRaises(ValueError): validar({**EJEMPLO[0], "identificador": "AS-001x"})

    def test_campo_extra(self):
        with self.assertRaises(ValueError): validar({**EJEMPLO[0], "extra": "x"})

    def test_vacio(self):
        self.assertEqual(evaluar([]), {"total": 0, "revisar": []})


class Log(unittest.TestCase):
    BASE = "2026-01-01T10:00:00Z servicio=portal-demo estado=OK ms=12"

    def test_registro(self):
        self.assertEqual(registro(self.BASE)["ms"], 12)

    def test_mixto(self):
        r = resumen(leer_muestra("mixto"))
        self.assertEqual(r["observados"], {"backup-demo": 3, "portal-demo": 3})
        self.assertEqual(r["errores"], {"backup-demo": 2, "portal-demo": 1})
        self.assertEqual(r["rechazos"], [7, 8])

    def test_fecha(self):
        with self.assertRaises(ValueError): registro(self.BASE.replace("01-01", "02-30"))

    def test_exceso(self):
        with self.assertRaises(ValueError): registro("x" * (MAX_LINEA + 1))

    def test_sufijo(self):
        with self.assertRaises(ValueError): registro(self.BASE + " basura")

    def test_latencia(self):
        with self.assertRaises(ValueError): registro(self.BASE.replace("ms=12", "ms=60001"))

    def test_lineas(self):
        with self.assertRaises(ValueError): resumen("\n".join([self.BASE] * 101))


class CSV(unittest.TestCase):
    def test_fixture(self):
        self.assertEqual(convertir(leer_fixture()), {"aceptados": 4, "por_tipo": {"estacion": 1, "servidor": 2, "servicio": 1}, "rechazados": [4, 5]})

    def test_cabecera(self):
        with self.assertRaises(ValueError): convertir("otro\nvalor\n")

    def test_columna_extra(self):
        self.assertEqual(convertir("identificador,tipo,criticidad,respaldo_verificado\nAS-001,servidor,5,true,x\n")["rechazados"], [1])

    def test_booleano(self):
        self.assertEqual(convertir("identificador,tipo,criticidad,respaldo_verificado\nAS-001,servidor,5,True\n")["rechazados"], [1])

    def test_comilla_incompleta(self):
        with self.assertRaises(ValueError): convertir('identificador,tipo,criticidad,respaldo_verificado\n"AS-001,servidor,5,true\n')


class Integridad(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.d = Path(self.t.name)
        (self.d / "reporte.txt").write_bytes(b"a")
        (self.d / "inventario.txt").write_bytes(b"b")

    def test_igual(self):
        self.assertEqual(comparar(self.d, manifiesto(self.d)), {"reporte.txt": "igual", "inventario.txt": "igual"})

    def test_distinto(self):
        m = manifiesto(self.d)
        (self.d / "reporte.txt").write_bytes(b"c")
        self.assertEqual(comparar(self.d, m)["reporte.txt"], "distinto")

    def test_ausente(self):
        m = manifiesto(self.d)
        (self.d / "reporte.txt").unlink()
        self.assertEqual(comparar(self.d, m)["reporte.txt"], "ausente")

    def test_tamano(self):
        (self.d / "reporte.txt").write_bytes(b"x" * 4097)
        with self.assertRaises(ValueError): huella(self.d / "reporte.txt")

    def test_manifiesto_invalido(self):
        with self.assertRaises(ValueError): comparar(self.d, {"otro": "x"})


class Mensajes(unittest.TestCase):
    def par(self):
        a, b = socket.socketpair()
        self.addCleanup(a.close)
        self.addCleanup(b.close)
        a.settimeout(1)
        b.settimeout(1)
        return a, b

    def test_dos(self):
        self.assertEqual(demostracion(), ["estado: OK", "respaldo: á"])

    def test_longitud(self):
        a, b = self.par()
        a.sendall(struct.pack("!H", MAX + 1))
        with self.assertRaises(ValueError): recibir(b)

    def test_truncado(self):
        a, b = self.par()
        a.sendall(b"\x00\x03a")
        a.shutdown(socket.SHUT_WR)
        with self.assertRaises(EOFError): recibir(b)

    def test_utf8(self):
        a, b = self.par()
        a.sendall(b"\x00\x01\xff")
        with self.assertRaises(UnicodeDecodeError): recibir(b)

    def test_envio_exceso(self):
        a, _ = self.par()
        with self.assertRaises(ValueError): enviar(a, "á" * 65)

    def test_dos_fragmentos(self):
        a, b = self.par()
        a.sendall(b"\x00")
        a.sendall(b"\x02OK")
        self.assertEqual(recibir(b), "OK")


class CLI(unittest.TestCase):
    def estado(self, args):
        f = io.StringIO()
        with redirect_stdout(f):
            codigo = main(args)
        return codigo, json.loads(f.getvalue())

    def test_ok(self):
        c, r = self.estado(["--muestra", "limpio", "--umbral", "4"])
        self.assertEqual(c, 0)
        self.assertFalse(r["alerta"])

    def test_alerta(self):
        c, r = self.estado(["--muestra", "limpio", "--umbral", "3"])
        self.assertEqual(c, 1)
        self.assertTrue(r["alerta"])

    def test_rechazo_precede(self):
        c, r = self.estado(["--muestra", "mixto", "--umbral", "1"])
        self.assertEqual(c, 3)
        self.assertTrue(r["alerta"])
        self.assertEqual(r["rechazos"], [7, 8])

    def test_argumentos(self):
        for args in (["--muestra", "otra"], ["--umbral", "0"]):
            with self.subTest(args=args), redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as ctx:
                    main(args)
                self.assertEqual(ctx.exception.code, 2)

