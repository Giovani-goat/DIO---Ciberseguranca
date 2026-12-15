# Laboratório de Cibersegurança com Python

Portfólio educacional com três projetos independentes para estudar conceitos de segurança em ambiente local e controlado.

## Projetos

| Projeto | Objetivo | Tecnologias |
|---|---|---|
| `01-ransomware-simulado` | Criptografia e recuperação de arquivos de teste | Python, Fernet |
| `02-keylogger-simulado` | Simulação consentida de registro de entradas no terminal | Python |
| `03-defesa-e-deteccao` | Guia prático de prevenção, detecção e resposta | Markdown, Python |

## Requisitos

- Python 3.10 ou superior
- `pip`
- Git (opcional, para publicar no GitHub)

## Execução rápida

Entre na pasta do projeto desejado e siga o respectivo README. Cada projeto é independente e possui suas próprias dependências.

## Organização para GitHub

Esta entrega está organizada como um monorepositório com três projetos independentes. Há duas maneiras boas de publicar:

1. **Três repositórios:** crie um repositório GitHub para cada pasta de projeto e copie apenas o conteúdo dela.
2. **Um repositório com branches:** mantenha este diretório como repositório principal e use branches como `ransomware-simulado`, `keylogger-simulado` e `defesa-deteccao`. Cada branch pode conter o projeto correspondente.

A primeira opção costuma ser mais clara para portfólio, pois cada repositório tem um objetivo e um README próprios.

## Limites de segurança

Os exemplos foram deliberadamente limitados a uso local e consentido:
- O simulador de ransomware só processa arquivos dentro de `test_data/`.
- A chave de recuperação é salva localmente; não há servidor nem transmissão de dados.
- O simulador de keylogger recebe texto digitado voluntariamente no próprio terminal. Não monitora teclado global, não fica oculto e não envia registros pela rede.

**Não execute experimentos com arquivos pessoais ou de terceiros.** Use somente os arquivos de teste gerados pelo próprio projeto.
