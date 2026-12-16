# Resultados e limitações

## Execução offline

A demonstração local analisa a wordlist didática incluída no repositório. Ela identifica padrões como senhas muito curtas, sequências numéricas e termos comuns. O resultado é uma classificação educativa, não uma avaliação criptográfica nem uma tentativa de login.

Para reproduzir:

```bash
python scripts/auditoria_offline.py
```

## Interpretação

A presença de padrões previsíveis demonstra por que listas de senhas comuns são perigosas. Uma política eficaz não deve depender apenas de regras de composição: comprimento, exclusão de senhas conhecidas como comprometidas, MFA e proteção contra tentativas repetidas são controles complementares.

## Limitações

- Metasploitable 2 não inicializou corretamente no VirtualBox.
- Não foi obtido nem validado IP de alvo.
- FTP, DVWA e SMB não foram testados.
- Medusa não foi executado.
- Os dados usados são inteiramente fictícios.
- Não há capturas de tela de ataques ou de serviços ativos.

Essas limitações são registradas para manter a rastreabilidade e não atribuir ao laboratório resultados que não foram observados.
