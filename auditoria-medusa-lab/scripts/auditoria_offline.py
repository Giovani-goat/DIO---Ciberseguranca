#!/usr/bin/env python3
"""Auditoria didática de uma wordlist local. Não realiza conexões de rede."""
from pathlib import Path
import sys

COMMON = {
    "123456", "12345678", "password", "senha", "admin",
    "qwerty", "abc123", "iloveyou", "welcome"
}

def classify(password: str) -> tuple[str, str]:
    p = password.strip()
    reasons = []
    if len(p) < 8:
        reasons.append("menos de 8 caracteres")
    if p.lower() in COMMON:
        reasons.append("senha muito comum")
    if p.isdigit():
        reasons.append("somente números")
    if p.lower() in {"senha123", "admin123", "password123"}:
        reasons.append("padrão previsível")
    if reasons:
        return "FRACA", "; ".join(dict.fromkeys(reasons))
    if len(p) >= 14 and any(c.islower() for c in p) and any(c.isupper() for c in p) and any(c.isdigit() for c in p) and any(not c.isalnum() for c in p):
        return "MENOS PREVISÍVEL", "comprimento maior e variedade de caracteres"
    return "REVISAR", "não atende ao critério didático de senha forte"

def main():
    default = Path(__file__).resolve().parents[1] / "wordlists" / "senhas-fracas-exemplo.txt"
    path = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else default
    if not path.is_file():
        raise SystemExit(f"Arquivo não encontrado: {path}")
    passwords = [line.strip() for line in path.read_text(encoding="utf-8").splitlines()
                 if line.strip() and not line.lstrip().startswith("#")]
    if not passwords:
        raise SystemExit("A lista está vazia.")
    print("AUDITORIA OFFLINE DE WORDLIST — SOMENTE DADOS DE TESTE")
    print(f"Arquivo: {path.name}")
    print("-" * 68)
    counts = {"FRACA": 0, "REVISAR": 0, "MENOS PREVISÍVEL": 0}
    for number, password in enumerate(passwords, 1):
        status, reason = classify(password)
        counts[status] += 1
        # Não imprime o conteúdo da senha: evita expor segredos no terminal/log.
        print(f"{number:02d}. {status:<18} | {reason}")
    print("-" * 68)
    print("Resumo:")
    for status, count in counts.items():
        print(f"  {status}: {count}")
    print("\nNota: heurística educativa; não mede entropia nem testa autenticação.")

if __name__ == "__main__":
    main()
