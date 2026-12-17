# Relatório técnico — Laboratório SQL Injection

> Relatório de referência baseado no código deste repositório e nos testes automatizados executados localmente. A análise pelo agente Hermes deve ser registrada separadamente nas capturas reais.

## Escopo

Aplicação didática de autenticação em Python com SQLite em memória. Nenhum serviço de rede, banco persistente ou dado real é utilizado.

## Achado: SQL Injection (CWE-89)

**Local:** `lab/login_vulnerable.py`, função `authenticate`.

**Evidência:** a consulta SQL é montada com f-string e incorpora diretamente `username` e `password` ao comando. Assim, uma entrada pode alterar a estrutura lógica da consulta.

**Impacto potencial:** contorno de autenticação e, em contextos mais amplos, acesso ou manipulação não autorizada de dados, conforme privilégios da conta de banco e operações disponíveis.

**Severidade no laboratório:** Alta para a propriedade de autenticação demonstrada, pois o teste reproduz bypass com uma entrada controlada. A severidade de um sistema real depende da exposição, privilégios e controles compensatórios; não deve ser extrapolada sem contexto.

## Correção

**Local:** `lab/login_fixed.py`, função `authenticate`.

A instrução SQL utiliza placeholders `?`, enquanto os valores são fornecidos separadamente como tupla ao método `execute`. O driver trata os valores como dados, não como sintaxe SQL.

## Validação automatizada

Comando:

```bash
python -m unittest discover -s lab -p 'test_*.py' -v
```

Resultado da execução realizada durante a preparação deste repositório: 4 testes aprovados.

- Login legítimo aceito nas duas versões.
- Senha incorreta rejeitada nas duas versões.
- Entrada de teste demonstra bypass na versão vulnerável.
- A mesma entrada é rejeitada na versão parametrizada.

## Limitações e recomendações adicionais

O laboratório usa senha em texto puro para manter o foco na demonstração de SQL Injection. Isso é deliberadamente simplificado e não deve ser usado em produção. Uma aplicação real deve armazenar hashes de senha com algoritmo apropriado (Argon2id, bcrypt ou scrypt), usar privilégio mínimo no banco, gerenciar segredos fora do código, limitar tentativas de autenticação e registrar eventos sem expor credenciais.
