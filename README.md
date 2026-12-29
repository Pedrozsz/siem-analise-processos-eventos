# SIEM com Wazuh: análise de processos e eventos

**Autor:** Pedro · **Período do laboratório:** dezembro de 2026

Neste projeto montei um laboratório com três máquinas virtuais para ver como um SIEM (Wazuh) coleta, correlaciona e alerta sobre a atividade de um ataque simulado. Este repositório é o write-up completo: ambiente, configuração, simulação, detecção, resposta automática e as evidências (prints) de tudo que executei.

> ⚠️ Uso exclusivamente educacional, em máquinas virtuais próprias e isoladas.

## Resultado em resumo

- Força bruta por SSH detectada pela minha regra **100101**, que aciona o **Active Response** (`firewall-drop`) e bloqueia o IP atacante.
- Habilitação da conta Convidado do Windows detectada pela minha regra **100200**.
- Criação, alteração de grupo e exclusão de contas, falhas de logon e alteração de arquivo (FIM) vistos no Discover.
- Dashboard com 3 painéis e eventos do Sysmon na WindowsVM.

Leia o **[relatório final](07-relatorio/relatorio.md)** para a história completa.

## Ambiente (3 VMs)

| VM | IP | Papel |
|---|---|---|
| **WindowsVM** (`Pedro-Windows`) | `192.168.197.130` | **Atacante** (agente Wazuh + Sysmon) |
| **UbuntuLinux** (`Pedro-Linux`, agente `UbuntuUser`) | `192.168.197.129` | **Vítima** (agente Wazuh, SSH) |
| **WazuhServer** (`pedroPC`) | `192.168.197.128` | **Manager + Indexer + Dashboard** |

![Topologia](05-evidencias/screenshots/01-ambiente/01-topologia.png)

## Como o repositório está organizado

| Pasta | Conteúdo |
|---|---|
| [`01-ambiente/`](01-ambiente/) | Topologia e instalação do Wazuh e dos agentes |
| [`02-configuracao/`](02-configuracao/) | Sysmon, FIM e regras personalizadas (100200 e 100101) |
| [`03-simulacao/`](03-simulacao/) | O que executei: força bruta SSH, contas e grupos, FIM |
| [`04-deteccao/`](04-deteccao/) | Como o Wazuh enxergou cada atividade, guia de leitura e dashboard |
| [`05-evidencias/`](05-evidencias/) | Todos os prints, com o índice do que cada um prova |
| [`06-resposta/`](06-resposta/) | Active Response: bloqueio automático do atacante |
| [`07-relatorio/`](07-relatorio/) | **Relatório final** |
| [`REFERENCIAS.md`](REFERENCIAS.md) | Documentação usada |

## Por onde começar

1. [`07-relatorio/relatorio.md`](07-relatorio/relatorio.md): visão completa e linha do tempo.
2. [`02-configuracao/regras-customizadas/`](02-configuracao/regras-customizadas/): as duas regras que criei e como depurei.
3. [`06-resposta/active-response/`](06-resposta/active-response/): configuração e teste do bloqueio automático.
