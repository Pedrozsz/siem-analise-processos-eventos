# Guia de leitura dos eventos

Como encontrar e interpretar, no dashboard, cada evento gerado em `03-simulacao/`.

## Como buscar
1. Menu ☰ → **Explore → Discover**.
2. Selecione o índice **`wazuh-archives-*`** (arquivamento). Alertas mostram só o que dispara regra; o *archives* mostra **todos** os eventos.
3. Ajuste o período (por exemplo, últimos 15 min ou 24 h) e filtre `agent.name` pela VM desejada.
4. Prefira buscar por **campo**. Exemplo: `data.win.system.eventID: 4720`. Nomes de campo diferenciam maiúsculas de minúsculas (`eventID`, não `eventid`).
5. **Atenção ao escrever regras:** no Discover o campo é `data.win.system.eventID`, mas **dentro do XML da regra** é `win.system.eventID` (sem `data.`).

## Eventos do Windows (log Security)

| Event ID | Significado | Como ler (`data.win.system.message`) |
|---|---|---|
| **4726** | Conta de usuário excluída | *Subject* = quem executou (conta, domínio, SID, Logon ID). *Target Account* = conta excluída (nome e SID). |
| **4720** | Conta de usuário criada | *Subject* = quem criou. *New Account* = nome e SID. *Attributes*: Primary Group ID, UAC antigo e novo. |
| **4732** | Membro adicionado a grupo local com segurança | *Subject* = quem adicionou. *Member* = **só o SID**, sem nome. *Group* = nome do grupo (Administrators). |
| **4624** | Logon bem-sucedido | Tipo de logon, conta, estação de trabalho, processo e pacote de autenticação. |
| **4625** | Falha de logon | Conta usada, tipo de logon e motivo da falha. Várias seguidas indicam tentativa de adivinhar senha. |
| **4733** | Membro removido de grupo local | Igual ao 4732, mas na remoção. |
| **4722** | Conta de usuário habilitada | Conta-alvo (`targetUserName`). Base da regra `100200` quando é a Guest. |

### Como interpretar os campos importantes

**SID (Security Identifier)** tem o formato `S-R-X-Y...`. O **último bloco é o RID** (identificador relativo da conta). RIDs conhecidos: `500` Administrador, `501` Convidado, `502` krbtgt. Contas criadas depois começam em `1000+` (`1001`, `1002`, ...).

**Descobrir o nome por trás de um SID** (como no 4732, que só mostra o SID): copie o SID, coloque entre aspas na busca e abra o primeiro evento; o campo de usuário-alvo mostra o nome.

**Primary Group ID 513:** em conta local significa grupo *Users*.

**UAC `0x15`** (do 4720) é a soma de flags: `0x10` conta normal + `0x4` senha não obrigatória + `0x1` conta desabilitada. Ou seja, a conta nasce **desabilitada e sem exigir senha**.

**Tipos de logon (4624)**

| Tipo | Significado |
|---|---|
| 2 | Interativo (console da VM) |
| 3 | Rede (por exemplo SMB) |
| 10 | RDP (remoto interativo) |
| 7 | Desbloqueio; um RDP também pode gerar este tipo |

O *Logon ID* permite seguir tudo o que ocorreu naquele logon. Em conta local, o "domínio" exibido é o nome do computador. Um nome antigo de host pode aparecer na estação de trabalho.

## Eventos SSH na UbuntuLinux

| O que procurar | Mensagem | Interpretação |
|---|---|---|
| Usuário inexistente | `Connection reset by invalid user <nome> ...` | Tentativa com conta que não existe |
| Senha errada | `Failed password for invalid user <nome> from <IP> port ...` | Falha de autenticação; repetida indica força bruta |
| Login válido | `Accepted password for <usuario> from <IP> port ...` | **Autenticação bem-sucedida** |
| Sessão aberta | `new session <N> of user <usuario>` | O SSH recebe um **ID de sessão** |
| Sessão fechada | `session closed for user <usuario>` / `Session <N> logged out` | Fim da sessão |

No Wazuh, o login com sucesso aparece como a regra **5715**, a senha errada de usuário existente como **5760** e a de usuário inexistente como **5710**.

**Correlação:** o PID do processo `sshd` liga o evento "sessão aberta" ao "sessão fechada". Na linha do evento, **View surrounding documents** mostra os eventos vizinhos.

## Eventos do Sysmon (WindowsVM)

Busca: `data.win.system.providerName:"Microsoft-Windows-Sysmon"`. O evento **1** (*Process Create*) traz o processo (`data.win.eventdata.image`), a linha de comando (`commandLine`) e o usuário. Serve para ver o que foi executado, por exemplo `net user` e `net localgroup`.
