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

Editei `/var/ossec/etc/ossec.conf` **no servidor**:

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

## 4. Testar

1. (Opcional) Ping contínuo da WindowsVM para a vítima: `ping -t 192.168.197.129`.
2. Na WindowsVM, tentar SSH com **usuário existente** e senha errada, **3 vezes** em menos de 2 minutos:
   ```powershell
   ssh ubuntuuser@192.168.197.129
   ```
   > Com um usuário inexistente (`fakeuser`) o Wazuh gera a regra `5710`, e a `100101` só conta a `5760`. Por isso o teste precisa de um usuário real.
3. No Discover (`wazuh-alerts-*`, período curto), buscar `rule.id:(5760 or 100101 or 651)`.

### Resultado (27/12/2026)

| Horário | `rule.id` | Descrição |
|---|---|---|
| 16:14:34 e 16:14:38 | 5760 | sshd: authentication failed |
| 16:14:42 | **100101** | Multiple SSH login failures observed from the same source IP |
| 16:14:44 | **651** | Host Blocked by firewall-drop Active Response |

O mesmo encadeamento (100101 e depois 651) também ocorreu em 16/12 e 19/12:

![Alertas 100101 e 651](../../05-evidencias/screenshots/06-resposta/05-alerta-100101-e-bloqueio.png)

No Ubuntu, `sudo iptables -L -n` mostrou `DROP` para `192.168.197.130` em `INPUT` e `FORWARD`. Em seguida removi as duas regras (passo 5) e a listagem final ficou vazia:

![iptables com DROP e remoção](../../05-evidencias/screenshots/06-resposta/06-iptables-drop.png)

### Se não aparecer o bloqueio

| Sintoma | O que verificar |
|---|---|
| Nem a regra 5760 aparece | O agente Linux está enviando o log do SSH? `sudo /var/ossec/bin/wazuh-control status` deve mostrar `wazuh-logcollector is running`. Se não, `sudo systemctl restart wazuh-agent`. Em um dos testes ele não estava rodando e nenhuma falha de SSH chegava ao Wazuh |
| Aparece a 5710 e não a 5760 | Foi usado usuário inexistente. Use um usuário real com senha errada |
| Aparece a 100101 e não o bloqueio | `firewall-drop` carregado? `sudo /var/ossec/bin/agent_control -L` no servidor. Confira o bloco `<active-response>` e reinicie o manager |
| Nada do agente chega | `agent_control -l` no servidor (agente **Active**?) e `sudo tail /var/ossec/logs/ossec.log` no Ubuntu |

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

A WindowsVM volta a ter acesso ao Ubuntu.

## Mitigações complementares
- Desabilitar login por senha no SSH e usar chaves.
- Bloquear login direto como `root`.
- Usar `fail2ban` ou limitar tentativas no próprio SSH.
- Definir `timeout` no Active Response para não deixar IPs bloqueados indefinidamente.
