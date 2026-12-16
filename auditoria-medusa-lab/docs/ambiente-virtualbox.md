# Preparação do ambiente no VirtualBox

## Topologia pretendida

| Máquina | Função | Rede |
|---|---|---|
| Kali Linux | Estação de auditoria | Adaptador Host-only |
| Metasploitable 2 | Alvo vulnerável de treinamento | Mesmo segmento Host-only |

A rede Host-only permite comunicação entre o host e as VMs sem expor diretamente o alvo à rede física. Uma rede interna também pode ser usada quando não for necessário acesso do host às VMs.

## Checklist de configuração

1. Confirme que a virtualização está habilitada no firmware do computador.
2. Confira se a imagem da VM foi extraída completamente. Imagens OVA devem ser importadas pelo menu **Arquivo → Importar Appliance**.
3. Se estiver usando um disco VMDK, crie uma VM Linux compatível e anexe o disco existente; não tente iniciar o arquivo compactado diretamente.
4. Nas configurações de cada VM, abra **Rede** e selecione o mesmo adaptador Host-only.
5. Confira se ambas estão no mesmo segmento IP e se não há conflito de endereços.
6. Inicie primeiro o alvo e depois a máquina Kali.
7. Não configure encaminhamento de portas do roteador para o alvo. Mantenha o laboratório isolado.

## Problemas comuns com Metasploitable 2

- **Arquivo ainda compactado:** extraia o arquivo antes de importar ou anexar o disco.
- **Formato incompatível:** OVA é importado como appliance; VMDK é um disco virtual que pode ser anexado a uma VM.
- **Controlador de disco:** se a VM não inicializar, confira o tipo de controlador ao qual o disco está conectado. Evite alterar várias opções ao mesmo tempo.
- **Arquitetura/virtualização:** confirme que o host suporta a arquitetura da imagem e que VT-x/AMD-V está habilitado.
- **Adaptador Host-only ausente:** crie ou habilite uma rede Host-only no gerenciador de redes do VirtualBox e selecione-a nas duas VMs.
- **Sem comunicação entre VMs:** verifique se ambas usam a mesma rede virtual e se estão no mesmo segmento.

> Não foi possível concluir a inicialização da VM Metasploitable 2 durante esta versão do projeto. Portanto, não há endereço IP de alvo nem evidência de conectividade registrados aqui.

## Segurança

Metasploitable 2 é intencionalmente vulnerável. Não o conecte em modo Bridge nem o exponha à internet. Use snapshots para retornar ao estado inicial e desligue as VMs ao terminar.
