# 04 · Detecção

Como o Wazuh enxergou o ataque.

| Subpasta | Guarde aqui |
|---|---|
| `alertas/` | Alertas exportados (JSON) ou tabela de resumo: horário, `rule.id`, nível, descrição |
| `dashboards/` | Queries/filtros usados e descrição das visualizações |

## Onde olhar

- **Dashboard:** *Threat Hunting → Events* (ou *Security events*), filtrando pelo agente da UbuntuLinux e pelo intervalo de tempo do ataque.
- **No servidor:** `sudo tail -f /var/ossec/logs/alerts/alerts.json`

## Tabela de resumo (preencha)

| Horário | Agente | `rule.id` | Nível | Descrição | MITRE ATT&CK |
|---|---|---|---|---|---|
| | ubuntu-vitima | | | | |

Para cada alerta importante, explique: **o que aconteceu, por que o Wazuh alertou, e qual o impacto**.

## 📸 Prints necessários (salvar em `05-evidencias/screenshots/04-deteccao/`)

| Arquivo | O que deve aparecer |
|---|---|
| `01-visao-geral.png` | Dashboard com o pico de eventos no horário do ataque |
| `02-lista-alertas.png` | Tabela de eventos filtrada pelo agente da vítima |
| `03-detalhe-alerta.png` | Alerta aberto mostrando `rule.id`, `rule.description`, `agent.name`, IP de origem (`192.168.197.130`) |
| `04-mitre.png` | Aba/seção MITRE ATT&CK com as técnicas associadas (se disponível) |
| `05-alerts-json.png` | Terminal do servidor mostrando o alerta em `alerts.json` |
