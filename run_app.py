import os
import sys
import subprocess
import venv
import shutil
from pathlib import Path


def info(msg: str):
    print(f"[INFO] {msg}")


def err(msg: str):
    print(f"[ERROR] {msg}")


def make_venv(venv_dir: Path):
    if venv_dir.exists():
        return
    info(f"Criando ambiente virtual em: {venv_dir}")
    builder = venv.EnvBuilder(with_pip=True, clear=False, symlinks=False, upgrade=False)
    builder.create(str(venv_dir))


def venv_python_path(venv_dir: Path) -> Path:
    if os.name == "nt":
        return venv_dir / "Scripts" / "python.exe"
    return venv_dir / "bin" / "python"


def run(cmd, cwd=None):
    info("Executando: " + " ".join(map(str, cmd)))
    return subprocess.run(cmd, cwd=cwd, check=True)


def main():
    root = Path(__file__).resolve().parent
    venv_dir = root / ".venv"
    app_file = root / "streamlit_app.py"
    req_file = root / "requirements.txt"

    if not app_file.exists():
        err(f"Arquivo não encontrado: {app_file}")
        sys.exit(1)
    if not req_file.exists():
        err(f"Arquivo não encontrado: {req_file}")
        sys.exit(1)

    # 1) Cria venv se necessário
    make_venv(venv_dir)
    py = venv_python_path(venv_dir)
    if not py.exists():
        err("Python do ambiente virtual não encontrado.")
        sys.exit(1)

    # 2) Atualiza pip e instala dependências
    try:
        run([str(py), "-m", "pip", "install", "--upgrade", "pip", "setuptools", "wheel"], cwd=root)
        run([str(py), "-m", "pip", "install", "-r", str(req_file)], cwd=root)
    except subprocess.CalledProcessError:
        err("Falha ao instalar dependências. Verifique sua conexão e tente novamente.")
        sys.exit(1)

    # 3) Executa o Streamlit
    try:
        run([str(py), "-m", "streamlit", "run", str(app_file)])
    except subprocess.CalledProcessError:
        err("Falha ao iniciar o Streamlit.")
        sys.exit(1)


if __name__ == "__main__":
    main()

