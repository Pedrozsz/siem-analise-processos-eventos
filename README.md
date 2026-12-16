# SIEM: análise de processos e eventos com Wazuh

Laboratório simples para demonstrar como um SIEM (Wazuh) coleta, correlaciona e alerta sobre eventos gerados por um ataque em um ambiente controlado. Este repositório é o **write-up** do projeto: documenta o ambiente, as configurações, o ataque simulado, as detecções e as evidências.

> ⚠️ Uso exclusivamente educacional, em máquinas virtuais próprias e isoladas.

## Ambiente (3 VMs)

| VM | IP | Papel |
|---|---|---|
| **WindowsVM** | `192.168.197.130` | **Atacante** (agente Wazuh + Sysmon) |
| **UbuntuLinux** | `192.168.197.129` | **Vítima** (agente Wazuh + Sysmon for Linux) |
| **WazuhServer** | `192.168.197.128` | **Manager + Indexer + Dashboard** (acesso administrativo por SSH) |

```
 [WindowsVM]  ──── ataque ────►  [UbuntuLinux]  ──── eventos/logs ────►  [WazuhServer]
 .130 (atacante)                  .129 (vítima)      agente → porta 1514     .128 (manager+indexer+dashboard)
```

## Estrutura do repositório

| Pasta | Conteúdo | Prints necessários |
|---|---|---|
| [`01-ambiente/`](01-ambiente/) | Topologia do lab e instalação do Wazuh e do agente | ✅ ver pasta |
| [`02-configuracao/`](02-configuracao/) | Configuração do agente, regras e decoders | ✅ ver pasta |
| [`03-simulacao/`](03-simulacao/) | Ataque executado a partir da WindowsVM | ✅ ver pasta |
| [`04-deteccao/`](04-deteccao/) | Alertas gerados e análise no dashboard | ✅ ver pasta |
| [`05-evidencias/`](05-evidencias/) | **Onde ficam todas as imagens e logs de prova** | |
| [`06-resposta/`](06-resposta/) | Active Response e mitigação | ✅ ver pasta |
| [`07-relatorio/`](07-relatorio/) | Relatório final | |
| [`REFERENCIAS.md`](REFERENCIAS.md) | Vídeos usados como base e o que cada um cobre | |

## Onde colocar as imagens de prova

**Todas as imagens ficam em [`05-evidencias/screenshots/`](05-evidencias/screenshots/)**, numa subpasta por fase (`01-ambiente`, `02-configuracao`, …). Cada README de fase tem uma tabela "📸 Prints necessários" com o **nome exato do arquivo** e **o que deve aparecer**. Leia [`05-evidencias/README.md`](05-evidencias/README.md) para as regras de nomenclatura.

## Status

- [x] Estrutura do repositório e guia de evidências
- [x] Vídeo 1 incorporado (agentes Windows/Linux e Sysmon)
- [x] Vídeo 2 incorporado (atividade em contas/SSH e leitura dos eventos)
- [x] Vídeo 3 incorporado (dashboard de 3 painéis)
- [x] Vídeo 4 incorporado (FIM e regra personalizada 100200)
- [x] Vídeo 5 incorporado (regra 100101 e Active Response)
- [ ] Vídeo 6 (aguardando transcrição)
- [x] `local_rules.xml` do lab (regra 100200)
- [ ] Alertas/`rule.id` reais das demais detecções
- [ ] Prints e logs de prova
- [ ] Relatório final
