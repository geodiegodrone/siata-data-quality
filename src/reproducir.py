"""Ejecutar desde la raíz. Detener la entrega ante errores de integridad."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys

ZIP = Path("data/datos_prueba_tecnica_SIATA.zip")
SHA = "2b04ceb1891e7ad524e2fb58e4576105d1c8cbe4169a9f3cdd13f37208f9f73d"


def verificar(path=ZIP):
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != SHA:
            raise ValueError("El ZIP no coincide con el original de la evaluación")


def main():
    verificar()
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MPLBACKEND="Agg")
    try:
        for args in [["unittest", "discover", "-s", "tests"]] + [
            ["src." + module] for module in
            "perfil indicadores control eda modelos anomalias relaciones panel contraste".split()
        ]:
            subprocess.run([sys.executable, "-m", *args], env=env, check=True)
    finally:
        verificar()


if __name__ == "__main__":
    main()
