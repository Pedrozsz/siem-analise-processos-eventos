# 04 · Detecção

Como o Wazuh enxergou a atividade de [`03-simulacao/`](../03-simulacao/). A explicação de **como buscar e ler** cada evento está em [`alertas/guia-leitura-eventos.md`](alertas/guia-leitura-eventos.md).

| Subpasta | Guarde aqui |
|---|---|
| `alertas/` | Guia de leitura, alertas exportados (JSON) e a tabela de resumo |
| `dashboards/` | [Dashboard de 3 painéis](dashboards/painel-soc-basico.md): queries e passo a passo |

## Resumo da detecção (preencha com o seu lab)

| Atividade | Máquina | Evento / log | Campo para buscar | `rule.id` / nível no Wazuh |
|---|---|---|---|---|
| Conta criada | Windows | Security 4720 | `data.win.system.eventID: 4720` | 60109 |
| Conta excluída | Windows | Security 4726 | `data.win.system.eventID: 4726` | 60111 |
| Adicionada ao grupo Administradores | Windows | Security 4732 | `data.win.system.eventID: 4732` | 60154 e 60170 |
| Login bem-sucedido (console / RDP) | Windows | Security 4624 | `data.win.system.eventID: 4624` | 60106 |
| Falha de login | Windows | Security 4625 | `data.win.system.eventID: 4625` | 60122 |
| Membro removido de grupo | Windows | Security 4733 | `data.win.system.eventID: 4733` | 60154 e 60170 |
| SSH com usuário inexistente | Ubuntu | `sshd` | `invalid user` | 5710 |
| SSH com senha errada (força bruta) | Ubuntu | `sshd` | `Failed password` | 5710 (usuário inexistente), 5760 (falha de autenticação) |
| SSH com sucesso | Ubuntu | `sshd` | `Accepted password` | |
| Comandos na sessão SSH | Ubuntu | Sysmon for Linux | `whoami`, `passwd` | |
| 3 falhas de SSH em 120 s (força bruta) | Ubuntu | `sshd` | `rule.id: 100101` | **100101** / 10 |
| Bloqueio automático do IP | Ubuntu | Active Response | `Host blocked by firewall-drop` | |
| Conta Guest habilitada | Windows | Security 4722 | `rule.id: 100200` | **100200** / 12 |
| Arquivo alterado / excluído | Windows | FIM (syscheck) | `rule.groups: syscheck` | **550** / 7 (alterado), **553** / 7 (excluído) |

## Evidências coletadas (18/12/2026)

**Falhas de login no Windows**, evento 4625, 3 ocorrências por volta das 22:18, todas pela regra nativa `60122`:

![Falhas de login 4625](../05-evidencias/screenshots/04-deteccao/05b-falhas-login-4625.png)

**Contas e grupos**, eventos 4720, 4722, 4726, 4732, 4733 e 4738 (13 ocorrências em 1 hora, entre 22:24 e 22:28), com as regras nativas que dispararam:

![Eventos de contas e grupos](../05-evidencias/screenshots/04-deteccao/02-tabela-eventos-contas-grupos.png)

> Nesta tabela o evento 4722 aparece pela regra nativa `60109`. A regra personalizada **100200** (Guest/Convidado habilitada) é mostrada mais abaixo.

**SSH com usuário inexistente**, `Failed password for invalid user fakeuser` vindo de `192.168.197.130`, todos pela regra nativa **`5710`**. Aparecem 6 eventos: 3 em 19/12 (17:19) e 3 em 10/12 (14:39 a 14:40), as duas execuções do teste. A coluna `full_log` mostra o horário em UTC (20:19), três horas à frente do horário local exibido na coluna *Time* (17:19).

![Falhas de SSH com fakeuser](../05-evidencias/screenshots/04-deteccao/07-ssh-failed-password.png)

## Regras personalizadas

| `rule.id` | Nível | O que detecta | Evento base | MITRE |
|---|---|---|---|---|
| **100200** | 12 | Conta **Guest** do Windows habilitada | Security 4722 | T1078 |
| **100101** | 10 | **3 falhas de SSH** do mesmo IP em 120 s (força bruta) | sshd (regra 5760) | T1110 |

XML e explicação em [`02-configuracao/regras-customizadas/`](../02-configuracao/regras-customizadas/). Quando a conta Guest é habilitada, disparam **duas** coisas: o alerta nativo genérico (`60109`, qualquer conta habilitada ou criada) e o **100200**, específico para a Guest.

### Evidência: regra 100200 disparando (19/12/2026)

A regra **100200** (Guest habilitada) gerou alerta às **18:04:16**, com `data.win.eventdata.targetUserName` igual a `Convidado`. Ela só disparou depois de ser corrigida para aceitar o nome em português (ver [`regras-customizadas/`](../02-configuracao/regras-customizadas/)).

![Alerta da regra 100200](../05-evidencias/screenshots/04-deteccao/12-alertas-regras-custom.png)

### Evidência: regra 100101 disparando (16/12/2026)

A regra **100101** (*Multiple SSH login failures observed from the same source IP*) disparou em **17:06:27** e **17:17:34**. Antes de cada disparo aparecem os alertas individuais das falhas (`sshd: authentication failed`, `PAM: User login failed`) e, no primeiro, também `syslog: User missed the password more than one time` e `sshd: connection reset`:

![Alerta da regra 100101](../05-evidencias/screenshots/04-deteccao/22-alerta-100101.png)

Isso mostra a diferença entre os alertas isolados e o alerta consolidado de força bruta, que é o gatilho do Active Response.

## FIM (arquivos)

| Atividade | Máquina | Mensagem no Wazuh |
|---|---|---|
| `payroll.txt` em `C:\CompanyData` alterado | Windows | Integrity checksum changed (`550`, nível 7) |
| `payroll.txt` em `C:\CompanyData` excluído | Windows | File deleted (`553`, nível 7) |

Onde ver: **Agents → (agente) → File Integrity Monitoring → Events**, ou no Discover com as colunas `syscheck.path`, `syscheck.event`, `rule.id`. Configuração em [`02-configuracao/fim-syscheck.md`](../02-configuracao/fim-syscheck.md).

![Eventos de FIM](../05-evidencias/screenshots/04-deteccao/18-fim-windows-eventos.png)

## 📸 Prints necessários (salvar em `05-evidencias/screenshots/04-deteccao/`)

| Arquivo | O que deve aparecer |
|---|---|
| `01-discover-filtro-windows.png` | *Discover* com `wazuh-archives-*`, filtro pela WindowsVM e período do teste |
| `02-evento-4726.png` *(opcional: a tabela acima já cobre)* | Evento 4726 aberto, com `data.win.system.message` (conta excluída) |
| `03-evento-4720.png` *(opcional: a tabela acima já cobre)* | Evento 4720 (conta criada), com Primary Group e UAC |
| `04-evento-4732.png` *(opcional: a tabela acima já cobre)* | Evento 4732 (adicionado a Administrators), com o SID do membro |
| `05-evento-4624.png` | Evento 4624, com tipo de logon visível |
| `06-ssh-invalid-user.png` | Evento SSH "invalid user" com IP de origem `192.168.197.130` |
| `08-ssh-accepted-password.png` | Evento `Accepted password` do usuário real |
| `09-ssh-sessao-aberta.png` | Evento `new session N of user ...` |
| `10-ssh-sessao-fechada.png` | Evento de sessão fechada e *View surrounding documents* |
| `11-sysmon-comandos.png` | Evento do Sysmon for Linux com o comando executado e o `TerminalSessionId` |
| `13-refresh-field-list.png` | *Index patterns → wazuh-archives → Refresh field list* (se foi necessário) |
| `17-dashboard-completo.png` | **Dashboard inteiro** com os 3 painéis e o nome visível |
| `20-fim-linux-alterado.png` *(opcional)* | FIM (agente Linux): *Integrity checksum changed* |
| `21-fim-linux-excluido.png` *(opcional)* | FIM (agente Linux): *File deleted* |
