# siem-analise-processos-eventos

Projeto simples de laboratório: instalar o Wazuh (SIEM), conectar agentes, simular ataques e documentar as detecções.

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `01-ambiente/` | Topologia do lab (diagrama) e passos de instalação do manager/dashboard |
| `02-configuracao/` | Config dos agentes, regras e decoders customizados |
| `03-simulacao/` | Ataques simulados (brute force SSH, FIM, malware de teste) e scripts |
| `04-deteccao/` | Alertas gerados, rule IDs, dashboards/queries |
| `05-evidencias/` | Screenshots e logs brutos (`alerts.json`, `ossec.log`) |
| `06-resposta/` | Active Response e ações de mitigação |
| `07-relatorio/` | Write-up final (resumo, timeline, MITRE ATT&CK, conclusões) |

## Fluxo sugerido
1. Montar o ambiente (manager + 1-2 agentes)
2. Configurar monitoramento (FIM, logs, SCA)
3. Simular ataques
4. Coletar alertas e evidências
5. Escrever o relatório em `07-relatorio/`
