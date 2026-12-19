# Dashboard: visão geral de atividade (3 painéis)

Dashboard que resume o que foi gerado em [`03-simulacao/`](../../03-simulacao/): falhas de login no Windows, mudanças de contas no Windows e falhas de SSH no Linux.

**Nome sugerido do dashboard:** `SIEM Wazuh - Visão geral de atividade`

## Como criar o dashboard

1. Menu ☰ → **Dashboards → Create new dashboard → Create new**.
2. Para cada painel: **Create new** → escolher o tipo de visualização → selecionar a fonte **`wazuh-archives-*`**.
3. Salvar cada painel (**Save and return**) e, no fim, salvar o dashboard com o nome acima.

## Pré-requisito: atualizar a lista de campos

Se ao buscar `data.win.system.eventID` o campo não aparecer, ou o evento mostrar o aviso *"No cached mapping for this field"*:

1. ☰ → **Dashboards Management → Index patterns**.
2. Abrir **`wazuh-archives-*`**.
3. Clicar em **Refresh field list** (canto superior direito) e confirmar.

No vídeo de referência a lista passou de cerca de 600 para 895 campos. Só depois disso o campo aparece nas agregações.

> Buscar apenas `4625` gera **falsos positivos** (por exemplo, chave de registro ou checagem de auditoria). Sempre busque pelo **campo** `data.win.system.eventID`.

## Painel 1: Metric · "Failed Windows Logon"

| Item | Valor |
|---|---|
| Tipo | Metric (número único) |
| Query | `data.win.system.eventID:4625` |
| Evento | **4625** = falha de logon no Windows |

Para gerar dados: no console da WindowsVM, tentar entrar com **senha errada 3 vezes**. Depois de atualizar, o painel mostra **3**.

**Resultado no lab:** o painel mostra **3**, as três falhas de login geradas na WindowsVM.

![Painel Failed Windows Logon](../../05-evidencias/screenshots/04-deteccao/14-painel-failed-logon.png)

## Painel 2: Line · "Windows account changes over time"

| Item | Valor |
|---|---|
| Tipo | Line |
| Query (DQL) | `data.win.system.eventID:(4720 or 4722 or 4723 or 4724 or 4725 or 4726 or 4732 or 4733 or 4738)` |
| Eixo Y | Count |
| Eixo X | Bucket **X-axis**, agregação **Date Histogram**, campo `timestamp` |
| Dividir séries | **Split series**, agregação **Terms**, campo `data.win.system.eventID` |
| Período | Últimas 6 horas (ajuste ao horário do seu teste) |

Os IDs monitorados:

| Event ID | Significado |
|---|---|
| 4720 | Conta criada |
| 4722 | Conta habilitada |
| 4723 / 4724 | Tentativa de troca / redefinição de senha |
| 4725 | Conta desabilitada |
| 4726 | Conta excluída |
| 4732 | Membro adicionado a grupo local |
| 4733 | Membro removido de grupo local |
| 4738 | Conta de usuário alterada |

**Utilidade:** um pico de 4720 (várias contas criadas em pouco tempo) fica evidente no gráfico.

**Resultado no lab:** os eventos aparecem divididos por Event ID (4738, 4722, 4732, 4733 e 4720) ao longo do tempo. Como todos ocorreram em poucos minutos, ficam como pontos no mesmo horário.

![Painel Windows Account Changes](../../05-evidencias/screenshots/04-deteccao/15-painel-account-changes.png)

## Painel 3: Data table · "Linux failed SSH authentication activity"

| Item | Valor |
|---|---|
| Tipo | Data table |
| Filtro | `agent.name` = agente da **UbuntuLinux** |
| Query | `"failed password"` |

Linhas (**Split rows**, agregação **Terms**), nesta ordem:

| # | Campo | O que mostra |
|---|---|---|
| 1 | `agent.name` | A máquina alvo |
| 2 | `timestamp` | Quando ocorreu |
| 3 | `data.srcuser` | Usuário usado na tentativa |
| 4 | `data.dstuser` | Usuário de destino (pode vir vazio; ative *Show missing values*) |
| 5 | `data.srcip` | **IP de origem** (deve ser `192.168.197.130`) |

> Se os nomes dos campos forem diferentes, abra um evento `Failed password` em **Discover** e veja quais campos de usuário e IP ele traz.

**Leitura rápida:** o painel mostra quem tentou entrar por SSH na Ubuntu e de onde.

**Resultado no lab:** três tentativas do usuário `fakeuser` contra o agente `UbuntuUser` (19/12/2026, ~17:19). O destino (`data.dstuser`) vem vazio (*Missing*), como esperado para usuário inexistente.

![Painel Linux Failed SSH Authentication](../../05-evidencias/screenshots/04-deteccao/16-painel-ssh-tabela.png)

> Para mostrar também **de onde** veio a tentativa, adicione ao painel uma linha *Terms* com o campo `data.srcip` (deve exibir `192.168.197.130`).

## 📸 Prints necessários (salvar em `05-evidencias/screenshots/04-deteccao/`)

Ver a tabela em [`../README.md`](../README.md) (itens 13 a 17).
