# Auditoria de Senhas em Laboratório — Kali Linux, Medusa e Defesa

> Projeto educacional adaptado para um laboratório controlado. A VM Metasploitable 2 não iniciou corretamente no VirtualBox durante a preparação; por isso, este repositório separa **o que foi implementado localmente** do **procedimento planejado para a validação com VMs**. Nenhum ataque contra sistemas reais foi realizado e nenhum resultado de rede é inventado.

## Objetivo

Estudar como tentativas repetidas de autenticação podem comprometer serviços com senhas fracas e documentar formas de reduzir esse risco. O roteiro original da atividade cita Kali Linux, Medusa, FTP, DVWA e SMB. Como alternativa reproduzível sem depender das VMs, foi criado um pequeno auditor offline de uma wordlist didática.

## O que existe neste repositório

- `scripts/auditoria_offline.py`: analisa uma lista local de senhas de exemplo e aponta padrões fracos. Não realiza conexões, login, força bruta ou enumeração de contas.
- `wordlists/senhas-fracas-exemplo.txt`: conjunto pequeno e fictício para demonstração.
- `docs/ambiente-virtualbox.md`: topologia prevista e checklist de diagnóstico da VM.
- `docs/metodologia.md`: explicação dos cenários FTP, formulário web/DVWA e SMB, além do papel do Medusa.
- `docs/resultados.md`: resultados da execução offline e limitações.
- `docs/mitigacoes.md`: recomendações defensivas.
- `docs/evidencias/README.md`: instruções para adicionar capturas reais, caso o laboratório seja concluído.

## Como executar a demonstração

Requisitos: Python 3.9 ou superior. Não há dependências externas.

```bash
python scripts/auditoria_offline.py
```

Para analisar outro arquivo de texto, com uma senha por linha:

```bash
python scripts/auditoria_offline.py caminho/para/suas-senhas.txt
```

Use somente dados fictícios ou credenciais de teste criadas para esse fim. Não coloque senhas reais neste repositório.

## Ambiente de laboratório planejado

A topologia pretendida é:

- Kali Linux: máquina de auditoria.
- Metasploitable 2: alvo intencionalmente vulnerável.
- Rede: segmento isolado `Host-only` ou rede interna, sem encaminhamento para redes externas.

O guia de configuração e diagnóstico está em [`docs/ambiente-virtualbox.md`](docs/ambiente-virtualbox.md).

## Ferramentas estudadas

- **Kali Linux**: distribuição voltada a testes de segurança.
- **Medusa**: ferramenta de auditoria de autenticação modular, capaz de testar serviços compatíveis.
- **DVWA**: aplicação web deliberadamente vulnerável para treinamento.
- **FTP/SMB**: serviços que podem expor autenticação a tentativas repetidas quando mal configurados.

Este repositório não afirma que esses serviços foram atacados. A demonstração executável é offline e não envia tráfego de rede.

## Principais aprendizados

1. Senhas previsíveis facilitam ataques de tentativa e erro.
2. Serviços expostos e sem limitação de tentativas ampliam o risco.
3. Uma rede isolada e alvos autorizados são requisitos básicos de um laboratório.
4. Controles como MFA, bloqueio progressivo, monitoramento e políticas de senha reduzem a exposição.
5. Documentar limitações é parte importante de um relatório técnico confiável.

## Escopo e ética

Todos os exemplos são para estudo. Não utilize ferramentas de auditoria contra endereços, contas ou serviços de terceiros sem autorização explícita. A wordlist incluída é fictícia e pequena. Não há credenciais reais, endereços de alvos ou dados pessoais no projeto.

## Status

- [x] Estrutura do projeto e documentação.
- [x] Demonstração offline reproduzível em Python.
- [x] Recomendações de mitigação.
- [ ] Inicialização funcional das VMs no VirtualBox.
- [ ] Validação prática dos serviços FTP, DVWA e SMB.
- [ ] Capturas de tela reais do laboratório.

Os itens não concluídos estão identificados como pendentes para evitar apresentar testes não executados como se fossem evidências.
