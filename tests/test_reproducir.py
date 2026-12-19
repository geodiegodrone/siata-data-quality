import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src import reproducir


class Integridad(unittest.TestCase):
    def test_rechaza_cambio(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "archivo.zip"
            path.write_bytes(b"alterado")
            with self.assertRaises(ValueError):
                reproducir.verificar(path)

    def test_verifica_incluso_si_falla(self):
        with patch.object(reproducir, "verificar") as check, patch.object(
            reproducir.subprocess, "run", side_effect=RuntimeError
        ):
            with self.assertRaises(RuntimeError):
                reproducir.main()
            self.assertEqual(check.call_count, 2)
