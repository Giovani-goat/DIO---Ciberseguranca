# Publicação no GitHub

## Opção A — um repositório por projeto (recomendado)

Para cada uma das três pastas:
1. Crie um repositório vazio no GitHub.
2. Copie o conteúdo da pasta correspondente para uma pasta local separada.
3. No terminal, dentro dessa pasta, execute:

```bash
git init
git add .
git commit -m "Initial commit: educational security lab"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/NOME-DO-REPO.git
git push -u origin main
```

Sugestões de nomes:
- `python-ransomware-simulator`
- `python-keylogger-awareness-demo`
- `cybersecurity-defense-lab`

## Opção B — um repositório com branches

Inicialize Git na raiz deste pacote e faça commits separados em branches. Para manter cada branch com apenas um projeto, crie uma branch órfã (`git switch --orphan ...`) e copie para a raiz dela somente os arquivos do projeto escolhido antes do commit. Isso é mais trabalhoso e menos intuitivo para quem visita o portfólio.

## Antes de publicar
- Não publique `lab_key.key`, logs reais ou dados pessoais.
- Confira o conteúdo de `git status`.
- Mantenha os exemplos limitados ao laboratório.
- Acrescente seu nome, turma, data e referências das aulas nos READMEs, se solicitado pela instituição.
