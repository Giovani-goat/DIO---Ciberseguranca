# 02 — Keylogger Simulado (modo consentido)

## Objetivo
Entender como um programa pode registrar entradas e por que esse tipo de registro representa um risco de privacidade.

## Limite intencional
Este exemplo **não** intercepta teclas do sistema, não registra atividade em outros aplicativos, não roda em segundo plano, não tenta se esconder e não transmite dados. O usuário digita ou cola voluntariamente uma frase no terminal, e o programa registra essa entrada em um arquivo local.

## Instalação e uso

Não há dependências externas. Na pasta do projeto:

```bash
python keylogger_demo.py
```

Digite uma frase de teste e pressione Enter. Digite `sair` para encerrar. O registro será salvo em `logs/entradas.txt`.

## Estrutura

```text
02-keylogger-simulado/
├── keylogger_demo.py
├── logs/
├── .gitignore
└── README.md
```

## Conceitos estudados
- Registro de eventos/entradas.
- Consentimento e privacidade.
- Risco de exposição de senhas e dados pessoais.
- Por que logs devem ser minimizados, protegidos e apagados quando não forem mais necessários.

## Experimento sugerido
Digite somente uma frase fictícia, por exemplo: `usuario_teste digitou uma mensagem demonstrativa`. Depois abra `logs/entradas.txt` e observe o registro com data e hora.
