# 01 — Ransomware Simulado

## Objetivo
Demonstrar, em uma pasta de laboratório, como a criptografia pode tornar arquivos ilegíveis sem a chave correta e como restaurá-los com uma rotina de descriptografia.

## Como funciona
1. O programa cria arquivos fictícios em `test_data/`.
2. `encrypt` criptografa apenas os arquivos dessa pasta.
3. Uma nota de resgate fictícia é criada para fins didáticos.
4. `decrypt` restaura os arquivos usando a chave local.

Este projeto **não** percorre o sistema, não altera arquivos fora da pasta de teste e não contém mecanismo de pagamento, rede ou propagação.

## Instalação

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
```

## Uso

```bash
python -m src.ransomware_sim create-samples
python -m src.ransomware_sim encrypt
python -m src.ransomware_sim decrypt
```

A chave fica em `lab_key.key`. Guarde-a: sem ela, não será possível recuperar os arquivos criptografados. Para repetir o experimento do zero, primeiro execute `decrypt`.

## Estrutura

```text
01-ransomware-simulado/
├── src/
│   └── ransomware_sim.py
├── test_data/
├── requirements.txt
├── .gitignore
└── README.md
```

## Conceitos estudados
- Criptografia simétrica autenticada (Fernet).
- Diferença entre criptografia e descriptografia.
- Gestão e proteção de chaves.
- Impacto da indisponibilidade de dados.
- Importância de backups offline e testados.
