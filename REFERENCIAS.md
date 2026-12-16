# Referências

## Vídeos usados como base

| # | Link | O que cobre | Usado em |
|---|---|---|---|
| 1 | https://youtu.be/fKWrY-Wbq2A | Criação das VMs (Windows 10 Pro e Ubuntu Server 24.04 com OpenSSH, 4 GB de RAM, NAT), instalação do agente Wazuh no Windows (MSI) e no Linux (DEB), exploração dos eventos em *Discover* e instalação do **Sysmon** no Windows e no Linux, enviando os logs ao Wazuh | `01-ambiente`, `02-configuracao` |
| 2 | https://youtu.be/QXzg8UU-4l0 | Geração de atividade (contas, grupos, login, SSH) e **como ler** os eventos 4720, 4726, 4732, 4624 e os logs SSH/Sysmon no Discover | `03-simulacao`, `04-deteccao` |
| 3 | https://youtu.be/e7453Rhj1_o | Primeiro dashboard no Wazuh: painéis Metric (falha de logon 4625), Line (mudanças de conta) e Data table (falhas de SSH); atualização da lista de campos do index pattern | `04-deteccao/dashboards` |
| 4 | https://youtu.be/wkfW_qu6kDw | FIM em tempo real no Windows e no Linux; criação da regra personalizada 100200 (Guest habilitada), uso de IA para rascunhar e depurar a regra | `02-configuracao`, `03-simulacao`, `04-deteccao` |
| 5 | https://youtu.be/jLJHIEmvXVY | Regra de força bruta por SSH (100101) e **Active Response** com `firewall-drop`: configuração, teste e como desfazer o bloqueio | `02-configuracao`, `06-resposta` |
| 6 | https://youtu.be/jspmnZVVKO4 | _aguardando transcrição_ | |

## Documentação
- Ultimate Windows Security (referência dos Event IDs): https://www.ultimatewindowssecurity.com
- Wazuh: https://documentation.wazuh.com
- Active Response (scripts padrão): https://documentation.wazuh.com/current/user-manual/capabilities/active-response/
- Sintaxe de regras do Wazuh: https://documentation.wazuh.com/current/user-manual/ruleset/ruleset-xml-syntax/rules.html
- Sysmon (Microsoft Learn): https://learn.microsoft.com/sysinternals/downloads/sysmon
- Sysmon for Linux: https://github.com/Sysinternals/SysmonForLinux
- Configuração `collect-all` do Sysmon for Linux (MSTIC-Sysmon): https://raw.githubusercontent.com/microsoft/MSTIC-Sysmon/refs/heads/main/linux/configs/collect-all.xml
- Configuração modular do Sysmon (Olaf Hartong): https://github.com/olafhartong/sysmon-modular
