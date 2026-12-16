# Metodologia e conceitos

## 1. Força bruta e password spraying

**Força bruta** é a tentativa repetida de combinações de senha para uma conta. **Password spraying** testa poucas senhas comuns em várias contas, buscando evitar bloqueios acionados por muitas tentativas em um único usuário. Ambos podem gerar alertas de autenticação e devem ser estudados apenas em ambiente autorizado.

## 2. Papel do Medusa

Medusa é uma ferramenta modular de auditoria de autenticação. Ela organiza tentativas contra serviços que oferecem autenticação remota. O uso depende de um alvo de laboratório, de um serviço habilitado e de contas de teste previamente criadas.

Nesta entrega, o Medusa foi estudado conceitualmente, mas **não foi executado contra FTP, HTTP/DVWA ou SMB**, pois o alvo Metasploitable 2 não ficou operacional no VirtualBox. Não se deve interpretar os exemplos conceituais como resultados de execução.

## 3. Cenários do desafio

### FTP
FTP pode permitir autenticação por usuário e senha. Senhas fracas, ausência de limitação de tentativas e transmissão sem proteção adequada aumentam o risco. Em produção, prefira SFTP ou FTPS conforme a necessidade, desabilite contas desnecessárias e monitore falhas de login.

### Formulário web / DVWA
Um formulário de login pode ser vulnerável quando não limita tentativas, não aplica atrasos e não registra eventos suspeitos. A DVWA é uma aplicação intencionalmente vulnerável para treinamento. A análise deve ocorrer apenas em uma instância local isolada.

### SMB
SMB é usado para compartilhamento de arquivos em redes Windows e ambientes compatíveis. Contas fracas e exposição desnecessária do serviço podem facilitar acesso indevido. Enumeração de usuários também pode revelar informação útil a um invasor; restrinja-a e monitore consultas incomuns.

## 4. Demonstração implementada

Para manter uma parte prática verificável sem depender da VM, o projeto inclui `scripts/auditoria_offline.py`. O script avalia uma wordlist fictícia localmente e sinaliza padrões comuns. Ele não tenta autenticar em nenhum serviço, não enumera usuários e não testa senhas de contas reais.

## 5. Como seria a validação completa

Em uma continuação do laboratório, seriam necessários: VMs inicializando corretamente, conectividade restrita entre elas, serviços de teste habilitados, contas fictícias, autorização documentada e evidências de cada etapa. Os resultados deveriam registrar data, configuração, serviço, comportamento observado e mitigação — sem publicar credenciais.
