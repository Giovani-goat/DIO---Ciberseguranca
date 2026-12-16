# Medidas de prevenção e mitigação

## Controles de autenticação

- Exigir senhas longas, únicas e não previsíveis.
- Bloquear ou sinalizar senhas conhecidas como comprometidas.
- Habilitar MFA sempre que possível.
- Aplicar limitação progressiva de tentativas e atrasos, evitando bloqueios permanentes fáceis de abusar.
- Desabilitar contas padrão, de demonstração ou sem uso.
- Remover serviços e protocolos que não sejam necessários.

## Controles de rede e serviço

- Restringir FTP/SMB a redes e hosts que realmente precisem deles.
- Preferir protocolos seguros e configurações atuais.
- Segmentar redes e aplicar regras de firewall de menor privilégio.
- Não expor serviços administrativos diretamente à internet.
- Manter sistemas e serviços atualizados.

## Monitoramento

- Registrar sucessos e falhas de autenticação.
- Alertar para muitas falhas em uma conta, tentativas distribuídas entre várias contas e origens incomuns.
- Correlacionar eventos entre serviços.
- Preservar logs com horário sincronizado e acesso restrito.

## Resposta a incidentes

1. Validar se o alerta corresponde a atividade legítima.
2. Identificar contas, serviços e origem envolvidos.
3. Bloquear ou limitar a origem conforme o procedimento da organização.
4. Redefinir credenciais potencialmente expostas e revogar sessões quando necessário.
5. Verificar persistência ou acessos subsequentes.
6. Registrar evidências e ajustar os controles para evitar recorrência.
