"""Demonstração consentida: registra somente linhas digitadas neste terminal."""

from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOG_DIR = ROOT / "logs"
LOG_FILE = LOG_DIR / "entradas.txt"


def main():
    LOG_DIR.mkdir(exist_ok=True)
    print("DEMONSTRAÇÃO DE REGISTRO — somente entrada voluntária neste terminal.")
    print("Não digite senhas, dados pessoais ou informações confidenciais.")
    print("Digite 'sair' para encerrar.\n")

    while True:
        entry = input("Texto de teste: ")
        if entry.strip().lower() == "sair":
            print("Demonstração encerrada.")
            break
        timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
        with LOG_FILE.open("a", encoding="utf-8") as log:
            log.write(f"[{timestamp}] {entry}\n")
        print("Entrada registrada localmente.")


if __name__ == "__main__":
    main()
