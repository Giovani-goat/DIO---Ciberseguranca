"""Simulador didático de criptografia limitado à pasta test_data/."""

from pathlib import Path
import argparse
from cryptography.fernet import Fernet, InvalidToken

ROOT = Path(__file__).resolve().parents[1]
LAB_DIR = (ROOT / "test_data").resolve()
KEY_FILE = ROOT / "lab_key.key"
NOTE_FILE = LAB_DIR / "LEIA-ME-RESGATE-SIMULADO.txt"
SAMPLES = {
    "exemplo1.txt": "Este é um arquivo fictício para o laboratório.\n",
    "exemplo2.txt": "Nenhum dado real deve ser usado neste exercício.\n",
}


def ensure_lab() -> None:
    LAB_DIR.mkdir(parents=True, exist_ok=True)


def create_samples() -> None:
    ensure_lab()
    for name, content in SAMPLES.items():
        path = LAB_DIR / name
        if not path.exists():
            path.write_text(content, encoding="utf-8")
    print(f"Arquivos de teste preparados em: {LAB_DIR}")


def load_or_create_key() -> Fernet:
    if not KEY_FILE.exists():
        KEY_FILE.write_bytes(Fernet.generate_key())
        print(f"Chave criada em: {KEY_FILE}")
    return Fernet(KEY_FILE.read_bytes())


def lab_files():
    """Retorna somente arquivos regulares diretamente dentro da pasta de laboratório."""
    ensure_lab()
    return [
        p for p in LAB_DIR.iterdir()
        if p.is_file() and p.name != NOTE_FILE.name and not p.name.endswith(".locked")
    ]


def encrypt() -> None:
    cipher = load_or_create_key()
    targets = lab_files()
    if not targets:
        print("Nenhum arquivo de teste encontrado. Execute create-samples.")
        return

    for path in targets:
        encrypted_path = path.with_name(path.name + ".locked")
        encrypted_path.write_bytes(cipher.encrypt(path.read_bytes()))
        path.unlink()
        print(f"Criptografado: {path.name} -> {encrypted_path.name}")

    NOTE_FILE.write_text(
        "RESGATE SIMULADO — EXERCÍCIO EDUCACIONAL\n\n"
        "Seus arquivos de teste foram criptografados pelo laboratório.\n"
        "Isto é apenas uma simulação local: não existe pagamento ou contato.\n"
        "Para recuperar os arquivos, execute: python -m src.ransomware_sim decrypt\n",
        encoding="utf-8",
    )
    print(f"Nota simulada criada: {NOTE_FILE.name}")


def decrypt() -> None:
    if not KEY_FILE.exists():
        print("Chave não encontrada. Não há como descriptografar sem a chave.")
        return
    cipher = Fernet(KEY_FILE.read_bytes())
    locked_files = sorted(LAB_DIR.glob("*.locked"))
    if not locked_files:
        print("Nenhum arquivo .locked encontrado.")
        return

    for path in locked_files:
        try:
            original = path.with_name(path.name[:-len(".locked")])
            original.write_bytes(cipher.decrypt(path.read_bytes()))
            path.unlink()
            print(f"Restaurado: {original.name}")
        except InvalidToken:
            print(f"Falha: chave inválida para {path.name}")
    if NOTE_FILE.exists():
        NOTE_FILE.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("create-samples", "encrypt", "decrypt"))
    action = parser.parse_args().action
    if action == "create-samples":
        create_samples()
    elif action == "encrypt":
        encrypt()
    else:
        decrypt()


if __name__ == "__main__":
    main()
