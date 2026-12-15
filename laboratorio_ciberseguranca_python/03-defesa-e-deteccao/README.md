# 03 — Defesa e Detecção

## Objetivo
Consolidar medidas de prevenção, identificação e resposta a ameaças como ransomware e keyloggers.

## Medidas de prevenção
- **Atualizações:** mantenha sistema operacional, navegador e aplicativos atualizados.
- **Privilégio mínimo:** use conta sem privilégios administrativos no dia a dia.
- **Backups:** mantenha cópias versionadas e offline/imutáveis; teste a restauração.
- **Antimalware/EDR:** mantenha proteção ativa e atualizada.
- **Firewall:** restrinja conexões de entrada e saída que não sejam necessárias.
- **E-mail e navegação:** desconfie de anexos inesperados, links encurtados e pedidos urgentes.
- **Autenticação:** use MFA e senhas exclusivas armazenadas em gerenciador confiável.
- **Treinamento:** ensine usuários a reconhecer phishing e a reportar incidentes.

## Sinais que merecem investigação
- Muitos arquivos renomeados ou modificados em pouco tempo.
- Extensões desconhecidas surgindo em documentos.
- Notas de resgate inesperadas.
- Processos desconhecidos com acesso incomum a arquivos.
- Soluções de segurança desativadas sem autorização.
- Registros ou processos tentando coletar entradas do usuário sem transparência.

Um sinal isolado não prova infecção. Correlacione alertas, horários, processos e eventos do sistema.

## Resposta inicial a suspeita de ransomware
1. Isole o dispositivo da rede (Wi-Fi/Ethernet) para reduzir propagação.
2. Não apague evidências nem execute ferramentas desconhecidas.
3. Avise a equipe responsável/TI.
4. Preserve logs e anote horário, mensagens e sintomas.
5. Verifique backups a partir de um dispositivo limpo.
6. Reinstale/recupere a partir de fontes confiáveis e troque credenciais potencialmente expostas.

Não conecte backups graváveis a uma máquina ainda suspeita de comprometimento.

## Sandbox e laboratório
Uma sandbox é um ambiente isolado para observar arquivos e processos sem expor o sistema principal. Para estudo, use máquinas virtuais descartáveis, snapshots, rede desativada ou controlada e amostras benignas. Nunca teste malware real em equipamento de uso diário.

## Conclusão
A defesa eficaz combina tecnologia, processos e comportamento humano. Backups recuperáveis, atualizações, privilégio mínimo, monitoramento e resposta rápida reduzem o impacto de incidentes.
