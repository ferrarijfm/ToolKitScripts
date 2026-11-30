import hashlib
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import mock_open, patch

from HashCalculator import calcular_sha256, escanear_pasta


class HashTest(unittest.TestCase):
    def test_leitura_sem_permissao_de_escrita(self):
        with patch("builtins.open", mock_open(read_data=b"abc")) as abrir:
            self.assertEqual(calcular_sha256("amostra"), hashlib.sha256(b"abc").hexdigest())
        abrir.assert_called_once_with("amostra", "rb")

    def test_pasta_inexistente(self):
        with tempfile.TemporaryDirectory() as pasta, redirect_stdout(io.StringIO()) as saida:
            escanear_pasta(str(Path(pasta, "inexistente")))
        self.assertIn("pasta válida", saida.getvalue())
