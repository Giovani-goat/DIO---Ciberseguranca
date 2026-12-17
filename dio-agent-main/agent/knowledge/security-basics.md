# Fundamentos de Segurança da Informação

## Conceitos
- **Ativo:** dado, sistema, serviço ou recurso que possui valor.
- **Ameaça:** causa potencial de um incidente.
- **Vulnerabilidade:** fraqueza que pode ser explorada por uma ameaça.
- **Risco:** combinação contextual de probabilidade e impacto.
- **Mitigação:** medida que reduz probabilidade, impacto ou exposição.

## Tríade CID (CIA)
- **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação.
- **Integridade:** informação e sistemas permanecem corretos e não são alterados indevidamente.
- **Disponibilidade:** serviços e dados permanecem acessíveis quando necessários.

## SQL Injection
Ocorre quando dados controlados pelo usuário são interpretados como parte da instrução SQL. A causa comum é concatenar ou interpolar entrada diretamente na consulta. A defesa primária é separar comando e valores com consultas parametrizadas. Validação de entrada é complementar, não substitui parametrização.

Referência: CWE-89 (Improper Neutralization of Special Elements used in an SQL Command). Consulte também OWASP Top 10, categoria Injection.

## Boas práticas
- Menor privilégio para contas de aplicação e banco.
- Segredos fora do código e fora do controle de versão.
- Senhas armazenadas com hash apropriado, nunca em texto puro.
- Logs sem senhas, tokens ou dados pessoais desnecessários.
- Atualizações, revisão de dependências, backups e testes.
- Testes de segurança apenas em ativos autorizados.

## Severidade
Avalie impacto e probabilidade no contexto real. Não trate uma classificação automática como verdade: documente premissas, exposição, controles compensatórios e incertezas.
