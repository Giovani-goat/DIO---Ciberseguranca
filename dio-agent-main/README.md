# GuardAI — Mentor de Cibersegurança

> Especialização do projeto-base DIO Agent para análise defensiva de vulnerabilidades.

O GuardAI é um agente consultivo de cibersegurança. Sua persona, base de conhecimento e Skill orientam a análise de vulnerabilidades, avaliação de risco, recomendação de correções e validação em ambiente autorizado. A especialização é feita por arquivos Markdown; nenhum modelo é treinado.

## O que foi desenvolvido

| Componente | Arquivo | Finalidade |
|---|---|---|
| Instruções do agente | `AGENTS.md` | Define identidade, limites e carregamento da Skill |
| Persona | `agent/persona.md` | Tom e especialização defensiva |
| Base de conhecimento | `agent/knowledge/security-basics.md` | Conceitos, CID, SQL Injection e boas práticas |
| Skill | `skills/vulnerability-analysis/SKILL.md` | Processo reproduzível de análise e relatório |
| Laboratório | `lab/` | Demonstração local de SQL Injection e correção |

## Ambiente previsto: Hermes

O repositório é aberto como diretório de trabalho do Hermes. O Hermes é o harness que executa o agente; o GuardAI é a especialização definida neste repositório.

1. Instale o Hermes seguindo a documentação oficial: https://hermes-agent.nousresearch.com/docs
2. Extraia/clonar este repositório.
3. Abra um terminal dentro da pasta `dio-agent-main` (a pasta que contém `AGENTS.md`).
4. Inicie o Hermes nesse diretório com `hermes`.
5. Para validar a Skill, solicite: `Leia skills/vulnerability-analysis/SKILL.md e siga o processo para analisar lab/login_vulnerable.py. Informe primeiro o escopo e as evidências.`

**Importante sobre GuardAI:** neste projeto, GuardAI é o nome do agente especializado, não uma integração externa independente. A proteção operacional depende também das configurações do Hermes e do isolamento do sistema operacional. Não desative aprovações nem execute o agente com privilégios administrativos desnecessários. A análise de segurança do próprio Hermes recomenda tratar scanners e heurísticas em processo como camadas auxiliares, não como fronteiras de isolamento: https://github.com/NousResearch/hermes-agent/blob/main/SECURITY.md

## Laboratório SQL Injection

O laboratório usa somente SQLite em memória, sem rede e sem dados reais. Ele contém:

- `lab/login_vulnerable.py`: consulta construída por interpolação de strings, intencionalmente vulnerável.
- `lab/login_fixed.py`: mesma função com consulta parametrizada.
- `lab/test_login.py`: testes automatizados para comparar os comportamentos.

Execute a partir da raiz do repositório:

```bash
python -m unittest discover -s lab -p 'test_*.py' -v
```

Resultado esperado: quatro testes aprovados. O caso de teste demonstra que a entrada `admin' --` contorna o login vulnerável e é recusada na versão parametrizada. Execute somente no laboratório local.

**Limitação didática:** o exemplo mantém senhas em texto puro para isolar o tema SQL Injection. Isso não é adequado para produção. Sistemas reais devem usar hash de senha apropriado (por exemplo, Argon2id, bcrypt ou scrypt), salt e parâmetros adequados, além de consultas parametrizadas.

## Evidências

O relatório técnico está em [`docs/relatorio-laboratorio.md`](docs/relatorio-laboratorio.md).

A pasta `docs/prints/` está reservada para capturas reais do Hermes. Não foram incluídas capturas fictícias. Para completar a evidência visual, registre:

1. Hermes aberto na raiz do repositório.
2. O agente lendo e seguindo a Skill.
3. A identificação da concatenação SQL vulnerável.
4. A recomendação de consulta parametrizada.
5. A execução dos testes automatizados e o resultado.

Use `docs/evidencias.md` como roteiro e legenda das capturas.

## Estrutura

```text
.
├── AGENTS.md
├── README.md
├── agent/
│   ├── persona.md
│   └── knowledge/security-basics.md
├── skills/vulnerability-analysis/
│   ├── SKILL.md
│   └── README.md
├── lab/
│   ├── login_vulnerable.py
│   ├── login_fixed.py
│   └── test_login.py
└── docs/
    ├── evidencias.md
    └── prints/
```

## Referências

- CWE-89 — Improper Neutralization of Special Elements used in an SQL Command: https://cwe.mitre.org/data/definitions/89.html
- OWASP Top 10 — Injection: https://owasp.org/Top10/A03_2021-Injection/
- Python `sqlite3` — placeholders: https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries
- Hermes Agent — documentação: https://hermes-agent.nousresearch.com/docs
- Hermes Agent — Security Policy: https://github.com/NousResearch/hermes-agent/blob/main/SECURITY.md

## Ética

Todos os testes deste repositório são demonstrativos e locais. Não utilize técnicas ou código deste laboratório contra sistemas de terceiros. Obtenha autorização explícita antes de qualquer avaliação fora do ambiente isolado.
