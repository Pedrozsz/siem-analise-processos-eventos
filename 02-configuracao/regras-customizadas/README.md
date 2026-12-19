# Regras customizadas

Arquivo: [`local_rules.xml`](local_rules.xml). No servidor fica em `/var/ossec/etc/rules/local_rules.xml` (dashboard: ☰ → **Server management → Rules → Custom rules → local_rules.xml**).

## O que tem no arquivo

| Regra | Origem | Função |
|---|---|---|
| `100001` | Exemplo que já vem no Wazuh | SSH com falha vindo do IP `1.1.1.1`. **Não é disparada pelo lab** (o IP do atacante é `192.168.197.130`). |
| **`100200`** | **Criada no projeto** | Alerta quando a conta **Guest (Convidado)** do Windows é **habilitada** |
| **`100101`** | **Criada no projeto** | **3 falhas de login SSH** do mesmo IP em 120 s (força bruta) |

Regras carregadas no dashboard (*Server management → Rules*), com ID, grupos e nível:

![Regras customizadas no dashboard](../../05-evidencias/screenshots/02-configuracao/12-regras-customizadas-dashboard.png)

## Regra 100200: Guest account habilitada

| Elemento | Valor | Significado |
|---|---|---|
| `id` | `100200` | IDs a partir de 100000 são reservados para regras locais |
| `level` | `12` | Alta importância. A escala vai de 0 a 16; 0 é ignorado e 15 é ataque severo |
| `if_sid` | `60103` | Só avalia eventos que já casaram com a regra nativa de auditoria de sucesso do Windows |
| `field win.system.eventID` | `^4722$` | Evento **4722**: conta de usuário habilitada |
| `field win.eventdata.targetUserName` (`pcre2`) | `(?i)^(guest\|convidado)$` | A conta habilitada é a **Guest** (Windows em inglês) ou **Convidado** (português), sem diferenciar maiúsculas |
| `mitre` | `T1078` | Técnica *Valid Accounts* (MITRE ATT&CK) |
| `group` | `windows, windows_account_management, account_enabled, guest_account` | Classificação do alerta |

**Por que existe:** o Wazuh já tem um alerta genérico ("user account enabled or created", regra `60109`) para **qualquer** conta habilitada ou criada. A regra `100200` é **mais específica**: avisa só quando é a conta Guest, que o Windows mantém desabilitada por padrão. Habilitá-la é um sinal de risco.

> 💡 A descrição da regra contém um prefixo (`MYDFIR-Steven`) herdado do vídeo de referência. Para o seu write-up você pode trocar por um nome seu e recarregar as regras.

## Regra 100101: múltiplas falhas de SSH (força bruta)

| Elemento | Valor | Significado |
|---|---|---|
| `id` / `level` | `100101` / `10` | Importância alta |
| `if_matched_sid` | `5760` | Conta ocorrências da regra nativa de **falha de autenticação SSH** |
| `frequency` / `timeframe` | `3` / `120` | **3 falhas em 120 segundos** |
| `same_source_ip` | — | As falhas precisam vir do **mesmo IP** |
| `mitre` | `T1110` | *Brute Force* |
| `group` | `authentication_failed, ssh_bruteforce, credential_access` | Classificação |

**Por que existe:** sem ela, o Wazuh gera alertas separados por falha (senha errada, conexão encerrada, falha de PAM) mas nada que diga "isso é força bruta". Esta regra resume as três falhas em **um alerta** e é o **gatilho do Active Response** (ver [`06-resposta/active-response/`](../../06-resposta/active-response/)).

> A regra foi rascunhada com ajuda de IA (pedido: "regra para ≥ 3 falhas de login SSH") e testada no lab.

**Disparo no lab (16/12/2026):** a regra gerou alerta às 17:06:27 e 17:17:34, logo depois das falhas individuais.

![Alerta da regra 100101](../../05-evidencias/screenshots/04-deteccao/22-alerta-100101.png)

## Como a regra 100200 foi depurada (lição aprendida)

O primeiro rascunho (gerado com ajuda de IA) **não disparou**. O que se descobriu:

| Problema | Correção |
|---|---|
| No **Discover**, o campo aparece como `data.win.system.eventID`, mas **dentro das regras o nome é `win.system.eventID`** (sem `data.`) | Remover o prefixo `data.` nos campos da regra |
| A regra não casava com as regras nativas do Windows | Alinhar os **grupos** (`windows`, `windows_security`, `account_changed`, `adduser`) e usar **`if_sid`** para encadear com a regra nativa |
| Como saber os grupos e o `if_sid` certos | Abrir o alerta nativo que disparou (`60109`/`60110`) em **Rules**, ver o XML e copiar o padrão |

**Problema de idioma (descoberto no teste):** a primeira versão usava `^Guest$` e **nunca disparou**, porque o Windows do lab está em **português** e a conta se chama **`Convidado`**. O evento 4722 existia (só a regra nativa `60109` alertava), mas o campo não casava. A correção foi aceitar os dois nomes com `type="pcre2"` e `(?i)^(guest|convidado)$`.

**Conclusão:** IA é bom ponto de partida e ajuda a depurar, mas **a regra precisa ser testada**, senão ela pode simplesmente nunca disparar.

## Como testar

1. Na WindowsVM (PowerShell ou CMD como administrador), desabilite e habilite a conta:
   ```
   net user convidado /active:no
   net user convidado /active:yes
   ```
   (em Windows em inglês, `guest`). O segundo comando gera o evento **4722**.
2. No dashboard, se editou a regra, salve o `local_rules.xml` e clique em **Reload**. Regras novas **não valem para eventos antigos**: gere o evento depois do reload.
3. No *Discover*, busque `rule.id: 100200` e adicione as colunas `rule.id` e `data.win.eventdata.targetUserName`.

### Resultado no lab (19/12/2026)

Comandos executados na WindowsVM:

![Comandos de teste](../../05-evidencias/screenshots/03-simulacao/09-teste-regra-100200.png)

Alerta da regra **100200** às 18:04:16, com a conta-alvo `Convidado`:

![Alerta 100200](../../05-evidencias/screenshots/04-deteccao/12-alertas-regras-custom.png)
