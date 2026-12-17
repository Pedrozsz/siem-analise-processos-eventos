# Active Response: bloqueio automático do atacante

Objetivo: quando o Wazuh detectar **3 falhas de login SSH** do mesmo IP, ele **bloqueia esse IP automaticamente** no firewall da vítima.

```
 WindowsVM (.130) ── 3 senhas erradas por SSH ──► UbuntuLinux (.129, agente)
                                                       │ evento
                                                       ▼
                                          WazuhServer (.128): regra 100101 dispara
                                                       │ Active Response (firewall-drop)
                                                       ▼
                                  UbuntuLinux executa o script e bloqueia 192.168.197.130
```

## 1. A regra que dispara a resposta (100101)

Em [`02-configuracao/regras-customizadas/local_rules.xml`](../../02-configuracao/regras-customizadas/local_rules.xml): **3 falhas** de autenticação SSH (`if_matched_sid 5760`) em **120 s** vindas do **mesmo IP**, nível 10, MITRE **T1110** (*Brute Force*).

Sem essa regra, o Wazuh só gerava alertas individuais (senha errada, conexão encerrada, falha de PAM), sem nada que indicasse força bruta.

## 2. Configurar o Active Response (no WazuhServer)

Editar `/var/ossec/etc/ossec.conf` **no servidor**:

```bash
sudo nano /var/ossec/etc/ossec.conf
```

Descer até o bloco `<active-response>` (depois do FIM). Os comandos já definidos por padrão incluem `disable-account`, `restart-wazuh`, `firewall-drop`, `host-deny`, `route-null`, `win_route-null` e `netsh`. O bloco de exemplo vem **comentado**: remova os marcadores `<!--` e `-->` e deixe assim:

```xml
<active-response>
  <disabled>no</disabled>
  <command>firewall-drop</command>
  <location>local</location>
  <rules_id>100101</rules_id>
</active-response>
```

| Elemento | Significado |
|---|---|
| `disabled` = `no` | Active Response ativo |
| `command` = `firewall-drop` | Script a executar. O nome deve ser **idêntico** ao do comando definido no arquivo. `firewall-drop` adiciona o IP à lista de bloqueio do firewall (iptables) |
| `location` = `local` | Executa **no agente que gerou o alerta**, ou seja, a UbuntuLinux |
| `rules_id` = `100101` | Só dispara quando **esta regra** é acionada |

Bloco configurado no `ossec.conf` do servidor:

![Bloco active-response](../../05-evidencias/screenshots/06-resposta/01-ossec-conf-active-response.png)

> 💡 Sem `<timeout>`, o bloqueio **fica até ser removido manualmente** (passo 5). Para desbloquear sozinho depois de um tempo, acrescente, por exemplo, `<timeout>600</timeout>` (segundos).

Salvar e reiniciar o manager:

```bash
sudo systemctl restart wazuh-manager
```

## 3. Verificar que foi carregado

```bash
sudo /var/ossec/bin/agent_control -L
```

A saída deve listar **`firewall-drop`** entre as respostas ativas disponíveis.

## 4. Testar (WindowsVM)

1. Ping contínuo para a vítima: `ping -t 192.168.197.129` (deve responder).
2. Em **outro** PowerShell, tentar SSH com senha errada **3 vezes**: `ssh <usuario>@192.168.197.129`.
3. O ping passa a dar **"Request timed out"**: a UbuntuLinux bloqueou o IP da Windows.
4. No dashboard (*Discover*, filtrando pelo agente Linux), aparecem a regra **"Multiple SSH login failures observed from the same source IP"** e, logo acima, o evento **"Host blocked by firewall-drop Active Response"**.

## 5. Desfazer o bloqueio (UbuntuLinux)

O bloqueio está na vítima, então a remoção é lá, **não no servidor**:

```bash
sudo iptables -L -n --line-numbers
```

A saída mostra `192.168.197.130` com `DROP` nas cadeias **INPUT** e **FORWARD**. Remover cada uma pelo número da linha:

```bash
sudo iptables -D INPUT 1
sudo iptables -D FORWARD 1
sudo iptables -L -n --line-numbers   # conferir que sumiu
```

O ping da WindowsVM volta a responder.

## Mitigações complementares (para o relatório)
- Desabilitar login por senha no SSH e usar chaves.
- Bloquear login direto como `root`.
- Usar `fail2ban` ou limitar tentativas no próprio SSH.
- Definir `timeout` no Active Response para não deixar IPs bloqueados indefinidamente.

## 📸 Prints necessários (salvar em `05-evidencias/screenshots/06-resposta/`)

| Arquivo | O que deve aparecer | Onde |
|---|---|---|
| `02-agent-control-L.png` | `agent_control -L` listando `firewall-drop` | WazuhServer |
| `03-ping-continuo.png` | Ping respondendo, e depois *Request timed out* | WindowsVM |
| `04-ssh-tres-falhas.png` | PowerShell com as 3 tentativas e *Permission denied* | WindowsVM |
| `05-alerta-100101-e-bloqueio.png` | *Discover* com a regra 100101 e o evento **Host blocked by firewall-drop** | navegador |
| `06-iptables-drop.png` | `iptables -L -n --line-numbers` com `192.168.197.130` em DROP | UbuntuLinux |
| `07-iptables-removido.png` | Comandos `iptables -D` e a listagem sem o IP | UbuntuLinux |
| `08-conectividade-restaurada.png` | Ping voltando a responder | WindowsVM |
