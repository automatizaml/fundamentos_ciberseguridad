import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "codigo"))
from integridad import main, resumen_valido, sha256_archivo  # noqa: E402

SCRIPT = Path(__file__).resolve().parents[1] / "codigo" / "integridad.py"


class TestIntegridad(unittest.TestCase):
    def setUp(self):
        self.temporal = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporal.cleanup)
        self.archivo = Path(self.temporal.name) / "documento.txt"
        self.archivo.write_bytes(b"abc")

    def test_vector_conocido(self):
        self.assertEqual(
            sha256_archivo(self.archivo),
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
        )

    def test_vacio(self):
        self.archivo.write_bytes(b"")
        self.assertEqual(
            sha256_archivo(self.archivo),
            "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        )

    def test_cambio_de_un_byte(self):
        esperado = sha256_archivo(self.archivo)
        self.archivo.write_bytes(b"abd")
        self.assertNotEqual(sha256_archivo(self.archivo), esperado)

    def test_formato_resumen(self):
        self.assertTrue(resumen_valido("a" * 64))
        self.assertFalse(resumen_valido("G" * 64))
        self.assertFalse(resumen_valido("a" * 63))

    def test_archivo_inexistente(self):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main([str(self.archivo) + ".inexistente"]), 2)

    def test_cli_coincide_y_no_coincide(self):
        esperado = sha256_archivo(self.archivo)
        coincidencia = subprocess.run(
            [sys.executable, str(SCRIPT), str(self.archivo), "--esperado", esperado.upper()],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(coincidencia.returncode, 0)
        self.assertIn("COINCIDE", coincidencia.stdout.splitlines())
        self.archivo.write_bytes(b"abd")
        diferente = subprocess.run(
            [sys.executable, str(SCRIPT), str(self.archivo), "--esperado", esperado],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(diferente.returncode, 1)
        self.assertIn("NO COINCIDE", diferente.stdout.splitlines())

    def test_cli_resumen_invalido(self):
        resultado = subprocess.run(
            [sys.executable, str(SCRIPT), str(self.archivo), "--esperado", "incorrecto"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(resultado.returncode, 2)
        self.assertIn("64", resultado.stderr)


if __name__ == "__main__":
    unittest.main()
