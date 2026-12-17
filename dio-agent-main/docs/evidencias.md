# Evidências de execução — GuardAI

Este documento organiza as evidências a serem capturadas durante uma execução real no Hermes. **Não contém prints simulados.**

| Ordem | Captura a registrar | O que deve ficar visível |
|---|---|---|
| 01 | Hermes iniciado na pasta do projeto | Terminal no diretório que contém `AGENTS.md` e início do Hermes |
| 02 | Carregamento da especialização | Resposta indicando leitura de `agent/persona.md` e `skills/vulnerability-analysis/SKILL.md` |
| 03 | Análise da versão vulnerável | Evidência da interpolação SQL em `lab/login_vulnerable.py` e explicação do risco |
| 04 | Recomendação de correção | Consulta parametrizada em `lab/login_fixed.py` |
| 05 | Testes do laboratório | Comando `python -m unittest discover -s lab -p 'test_*.py' -v` e quatro testes aprovados |

Salve as imagens nesta pasta com nomes `01-hermes-iniciado.png`, `02-skill-carregada.png` etc. Remova qualquer token, chave, e-mail ou dado pessoal antes de publicar.

## Registro técnico esperado

- A versão vulnerável concatena valores fornecidos pelo usuário na instrução SQL.
- A versão corrigida utiliza placeholders `?` e envia os valores em uma tupla separada.
- O teste de laboratório verifica login legítimo, senha incorreta e a tentativa de injeção nos dois cenários.
- O resultado dos testes deve ser capturado após execução real; não basta copiar o resultado esperado deste README.
