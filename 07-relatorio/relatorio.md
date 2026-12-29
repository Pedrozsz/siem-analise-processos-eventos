# Relatório: análise de processos e eventos com Wazuh SIEM

**Autor:** Pedro · **Data:** dezembro de 2026 · **Uso:** educacional, em VMs isoladas

## 1. Resumo

Montei um laboratório com três VMs para observar como o Wazuh coleta, correlaciona e alerta sobre atividade suspeita. Executei força bruta por SSH, criação e habilitação de contas e grupos no Windows, falhas de logon e alteração de arquivo monitorado (FIM). Criei duas regras personalizadas (100200 e 100101), configurei Active Response e montei um dashboard com 3 painéis. O principal aprendizado foi que regras escritas sem testar (inclusive as geradas por IA) falham: a regra 100200 só passou a disparar depois de considerar o idioma do Windows (pt-BR).

## 2. Objetivo

Verificar, na prática, se o Wazuh detecta e responde a uma sequência de ações comuns em um ataque: força bruta por SSH, criação e elevação de contas, habilitação da conta Convidado, alteração de arquivos e processos executados no Windows (Sysmon). Também queria escrever e testar regras próprias e acionar uma resposta automática.

## 3. Ambiente

![Topologia](../05-evidencias/screenshots/01-ambiente/01-topologia.png)

| VM | IP | Papel |
|---|---|---|
| WindowsVM (`Pedro-Windows`) | 192.168.197.130 | Atacante (também com agente Wazuh) |
| UbuntuLinux (`Pedro-Linux`, agente `UbuntuUser`) | 192.168.197.129 | Vítima, agente Wazuh |
| WazuhServer (`pedroPC`) | 192.168.197.128 | Manager + Indexer + Dashboard |

Detalhes e prints de IP/agentes: [`01-ambiente`](../01-ambiente/README.md).

## 4. Metodologia

1. Instalação do Wazuh (all-in-one) e dos agentes (MSI no Windows, DEB no Linux). Ambos ficaram **Active**.
2. Sysmon instalado na WindowsVM, enviando eventos ao Wazuh (canal `Microsoft-Windows-Sysmon/Operational`).

   ![Eventos Sysmon no Discover](../05-evidencias/screenshots/02-configuracao/05-discover-sysmon-windows.png)

3. FIM no Windows sobre `C:\CompanyData` ([config](../02-configuracao/fim-syscheck.md)).
4. Regras personalizadas ([local_rules.xml](../02-configuracao/regras-customizadas/local_rules.xml)):
   - **100200** (nível 12): conta Guest/Convidado habilitada (evento 4722), MITRE T1078.
   - **100101** (nível 10): 3 falhas SSH (regra 5760) em 120 s do mesmo IP, MITRE T1110.
5. Active Response `firewall-drop` ligado à regra 100101, configurado no `ossec.conf` do manager ([detalhes](../06-resposta/README.md)).
6. Dashboard com 3 painéis: falhas de logon (4625), mudanças de conta e tabela de falhas SSH.

![ossec.conf com Active Response](../05-evidencias/screenshots/06-resposta/01-ossec-conf-active-response.png)

## 5. Atividades e resultados

| Data | Atividade | Resultado |
|---|---|---|
| 10/12 | SSH com usuário inexistente `fakeuser` | Regra 5710 (usuário inválido) |
| 10/12 | Criação, alteração e exclusão de `payroll.txt` | FIM: regra 550 (modificado) e 553 (excluído) |
| 16/12 | Força bruta SSH | Regra 100101 disparou (17:06 e 17:17) |
| 18/12 | Logons falhos no Windows | Evento 4625, regra 60122 |
| 18/12 | Conta `stundent1` criada, adicionada a `administradores` e excluída | Regras 60109, 60110, 60111, 60154/60170 |
| 19/12 | Habilitação da conta Convidado | Regra 100200 disparou às 18:04:16 |
| 19/12 | Força bruta SSH | Regra 100101 e bloqueio pelo Active Response (651) às 17:20 |
| 27/12 | Força bruta SSH com usuário real (3 falhas) | 5760 (16:14:34 e 16:14:38), 100101 (16:14:42) e 651 (16:14:44) |
| 27/12 | Sysmon na WindowsVM | Eventos de *Process Create* (ID 1) no Discover |

### 5.1 Força bruta SSH

![Falhas SSH](../05-evidencias/screenshots/03-simulacao/05-ssh-falhas.png)
![Failed password no Discover](../05-evidencias/screenshots/04-deteccao/07-ssh-failed-password.png)
![Login SSH bem-sucedido](../05-evidencias/screenshots/03-simulacao/06-ssh-login-ok.png)
![Alerta 100101](../05-evidencias/screenshots/04-deteccao/22-alerta-100101.png)

Login bem-sucedido no Discover (regra 5715, usuário `ubuntuuser`, origem `192.168.197.130`):

![Accepted password](../05-evidencias/screenshots/04-deteccao/08-ssh-accepted-password.png)

### 5.2 Contas e grupos no Windows

![Criar usuário](../05-evidencias/screenshots/03-simulacao/03-criar-usuario.png)
![Admin e exclusão](../05-evidencias/screenshots/03-simulacao/04-admin-e-exclusao.png)
![Tabela de eventos](../05-evidencias/screenshots/04-deteccao/02-tabela-eventos-contas-grupos.png)
![Falhas 4625](../05-evidencias/screenshots/04-deteccao/05b-falhas-login-4625.png)

### 5.3 Regra 100200 (Guest habilitada)

![Teste da regra](../05-evidencias/screenshots/03-simulacao/09-teste-regra-100200.png)
![Alertas das regras customizadas](../05-evidencias/screenshots/04-deteccao/12-alertas-regras-custom.png)

### 5.4 FIM

![FIM config](../05-evidencias/screenshots/02-configuracao/10-fim-config-windows.png)
![FIM eventos](../05-evidencias/screenshots/04-deteccao/18-fim-windows-eventos.png)

### 5.5 Dashboard

![Failed logon](../05-evidencias/screenshots/04-deteccao/14-painel-failed-logon.png)
![Account changes](../05-evidencias/screenshots/04-deteccao/15-painel-account-changes.png)
![SSH tabela](../05-evidencias/screenshots/04-deteccao/16-painel-ssh-tabela.png)

### 5.6 Active Response

A cadeia completa foi observada: falhas de senha SSH (regra 5760), correlação pela regra 100101 e, em seguida, o alerta 651 (*Host Blocked by firewall-drop Active Response*) para o IP `192.168.197.130`. Isso ocorreu em 16/12, 19/12 e 27/12 (16:14:34 a 16:14:44).

![Alertas 100101 e 651](../05-evidencias/screenshots/06-resposta/05-alerta-100101-e-bloqueio.png)

No Ubuntu, o `iptables -L -n` mostra o `DROP` do IP atacante em `INPUT` e `FORWARD`. Em seguida o bloqueio foi removido manualmente com `iptables -D INPUT 1` e `-D FORWARD 1`, e a listagem final ficou vazia.

![iptables com DROP e remoção](../05-evidencias/screenshots/06-resposta/06-iptables-drop.png)

## 6. Mapeamento MITRE ATT&CK

| Técnica | Atividade | Origem |
|---|---|---|
| T1110 Brute Force | SSH com senhas erradas | Regra 100101 |
| T1078 Valid Accounts | Conta Convidado habilitada | Regra 100200 |
| T1136.001 Create Account: Local (sugerido) | Criação de `stundent1` | Eventos 4720 |
| T1098 Account Manipulation (sugerido) | Inclusão em `administradores` | Eventos 4732 |

## 7. Lições aprendidas

- **Idioma importa:** no Windows pt-BR a conta é `Convidado`, não `Guest`. A regra 100200 só funcionou com `(?i)^(guest|convidado)$` e `type="pcre2"`.
- **Prefixo `data.`:** no Discover o campo é `data.win.system.eventID`; dentro da regra XML é `win.system.eventID`.
- **Reload não é retroativo:** regras novas valem só para eventos novos; é preciso repetir a ação depois do Reload.
- **Atualizar a lista de campos** do index pattern para os campos aparecerem em filtros e painéis.
- **Regras geradas por IA precisam de teste**, como ocorreu com a 100200.
- **Horário:** a coluna Time do Discover está em horário local (UTC-3); o `full_log` mostra UTC.
- **Active Response sem `<timeout>`** mantém o bloqueio até remoção manual (`iptables -D`).
- **Usuário inexistente não dispara a 100101:** `fakeuser` gera a regra 5710, e a 100101 conta a 5760 (usuário existente com senha errada). O teste do bloqueio precisa de um usuário real.
- **O logcollector do agente pode parar:** em um teste, o `wazuh-logcollector` do Ubuntu não estava rodando e nenhuma falha de SSH chegava ao Wazuh. O diagnóstico foi `wazuh-control status` e `systemctl restart wazuh-agent`. No Ubuntu recente o `auth.log` fica vazio, e o agente lê o `journald`.
- **Busca por texto livre engana:** pesquisar `10010` no Discover retornou o evento 10010 do Windows, e não o que eu queria. Sempre buscar pelo campo (`rule.id:`).

## 8. Mitigações recomendadas

- SSH somente com chave, `fail2ban` ou equivalente e bloqueio por IP.
- Manter a conta Convidado desabilitada e alertar sobre alterações no grupo de administradores.
- Definir `<timeout>` no Active Response e uma lista de IPs confiáveis (whitelist).

## 9. Limitações

- Ambiente pequeno e controlado; sem tráfego legítimo realista.
- A descrição da regra 100200 foi renomeada depois do print `12-regras-customizadas-dashboard.png`, que ainda mostra o nome antigo.
- O FIM do Linux está configurado (`/opt/company-data`), mas não gerei eventos de teste nele.
- Não instalei o Sysmon for Linux. A telemetria da UbuntuLinux vem do agente (journald), que já cobre o SSH.
- O Active Response foi testado sem `timeout`, então o bloqueio só saiu com remoção manual.

## 10. Referências

Ver [`REFERENCIAS.md`](../REFERENCIAS.md) para a documentação que usei. Todos os prints estão indexados em [`05-evidencias/`](../05-evidencias/README.md).
