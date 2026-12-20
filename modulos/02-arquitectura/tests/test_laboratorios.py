"""Pruebas de los cinco programas Python (sin dependencias externas)."""
import os
from pathlib import Path
import struct
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "codigo"))
from representacion import crear_registro, leer_registro
from cpu_simulada import CPU
from memoria_virtual import Memoria
from persistencia import actualizar, leer
from perfil_equipo import perfil


class TestRepresentacion(unittest.TestCase):
    def test_texto_multibyte(self):
        registro = crear_registro("á")
        self.assertEqual(registro.hex(), "534144310002c3a1")
        self.assertEqual(leer_registro(registro), "á")

    def test_truncado(self):
        with self.assertRaises(ValueError):
            leer_registro(crear_registro("á")[:-1])

    def test_longitud_maxima(self):
        self.assertEqual(leer_registro(crear_registro("x" * 120)), "x" * 120)
        with self.assertRaises(ValueError):
            crear_registro("x" * 121)

    def test_cabecera_insuficiente(self):
        with self.assertRaises(ValueError):
            leer_registro(b"SAD")

    def test_identificador(self):
        with self.assertRaises(ValueError):
            leer_registro(b"XYZ1\x00\x00")

    def test_bytes_extra(self):
        with self.assertRaises(ValueError):
            leer_registro(crear_registro("ok") + b"x")

    def test_longitud_declarada_excesiva(self):
        with self.assertRaises(ValueError):
            leer_registro(b"SAD1" + struct.pack(">H", 121) + b"x" * 121)

    def test_utf8_invalido(self):
        with self.assertRaises(UnicodeDecodeError):
            leer_registro(b"SAD1\x00\x01\xff")


class TestCPU(unittest.TestCase):
    def test_resultado_y_carga(self):
        c = CPU()
        traza = c.ejecutar([("MOV", "A", 5), ("MOV", "B", 7), ("ADD", "A", "B"), ("STORE", 0, "A"), ("LOAD", "B", 0), ("HALT",)])
        self.assertEqual(c.memoria[0], 12)
        self.assertEqual(c.registros["B"], 12)
        self.assertEqual(len(traza), 6)
        self.assertTrue(c.detenida)

    def test_reduccion_modular(self):
        c = CPU()
        c.ejecutar([("MOV", "A", 255), ("MOV", "B", 1), ("ADD", "A", "B"), ("HALT",)])
        self.assertEqual(c.registros["A"], 0)

    def test_direccion_negativa_y_excesiva(self):
        for direccion in (-1, 8):
            with self.subTest(direccion=direccion):
                with self.assertRaises(ValueError):
                    CPU().ejecutar([("STORE", direccion, "A")])

    def test_registro_invalido(self):
        with self.assertRaises(ValueError):
            CPU().ejecutar([("MOV", "Z", 9)])

    def test_limite_de_pasos(self):
        with self.assertRaises(RuntimeError):
            CPU().ejecutar([("JMP", 0)], max_pasos=3)

    def test_inmediato_fuera_de_rango(self):
        with self.assertRaises(ValueError):
            CPU().ejecutar([("MOV", "A", 256)])


class TestMemoria(unittest.TestCase):
    def test_espacios_distintos(self):
        m = Memoria()
        m.mapear("A", 2, 1, "rw")
        m.mapear("B", 2, 3, "rw")
        m.escribir("A", 37, 17)
        m.escribir("B", 37, 99)
        self.assertEqual((m.leer("A", 37), m.leer("B", 37)), (17, 99))
        self.assertEqual((m.traducir("A", 37, "r"), m.traducir("B", 37, "r")), (21, 53))

    def test_permiso_escritura(self):
        m = Memoria()
        m.mapear("A", 0, 0, "r")
        with self.assertRaises(PermissionError):
            m.escribir("A", 0, 1)

    def test_permiso_ejecucion(self):
        m = Memoria()
        m.mapear("A", 0, 0, "rw")
        with self.assertRaises(PermissionError):
            m.traducir("A", 0, "x")

    def test_ausencia_y_direccion_negativa(self):
        m = Memoria()
        with self.assertRaises(MemoryError):
            m.leer("A", 0)
        with self.assertRaises(ValueError):
            m.leer("A", -1)

    def test_no_permite_wx(self):
        with self.assertRaises(ValueError):
            Memoria().mapear("A", 0, 0, "rwx")

    def test_comparticion_deliberada(self):
        m = Memoria()
        m.mapear("A", 0, 0, "rw")
        m.mapear("B", 1, 0, "r")
        m.escribir("A", 5, 42)
        self.assertEqual(m.leer("B", 21), 42)


class TestPersistencia(unittest.TestCase):
    def test_actualizacion_y_rechazo(self):
        with tempfile.TemporaryDirectory() as d:
            ruta = Path(d) / "registro.json"
            inicial = {"version": 1, "monto": 1000}
            actualizar(ruta, inicial)
            bytes_previos = ruta.read_bytes()
            with self.assertRaises(ValueError):
                actualizar(ruta, {"version": 2, "monto": -10})
            self.assertEqual(ruta.read_bytes(), bytes_previos)
            self.assertEqual(leer(ruta), inicial)
            actualizar(ruta, {"version": 2, "monto": 1200})
            self.assertEqual(leer(ruta), {"version": 2, "monto": 1200})

    def test_fallo_replace_conserva_original_y_limpia(self):
        with tempfile.TemporaryDirectory() as d:
            ruta = Path(d) / "registro.json"
            inicial = {"version": 1, "monto": 1000}
            actualizar(ruta, inicial)
            with patch("persistencia.os.replace", side_effect=OSError("fallo simulado")):
                with self.assertRaises(OSError):
                    actualizar(ruta, {"version": 2, "monto": 1200})
            self.assertEqual(leer(ruta), inicial)
            self.assertEqual(list(Path(d).iterdir()), [ruta])

    def test_rechazo_tipo_booleano(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                actualizar(Path(d) / "registro.json", {"version": True, "monto": 0})


class TestPerfil(unittest.TestCase):
    def test_invariantes_del_proceso(self):
        p = perfil()
        self.assertEqual(p["pid_propio"], os.getpid())
        self.assertEqual(p["bits_puntero_proceso"], struct.calcsize("P") * 8)
        self.assertIn(p["orden_bytes"], {"little", "big"})


if __name__ == "__main__":
    unittest.main()
