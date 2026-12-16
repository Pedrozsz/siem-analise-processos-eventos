# 01 · Ambiente

## Topologia

| VM | Hostname sugerido | IP | Papel | Agente Wazuh |
|---|---|---|---|---|
| WindowsVM | `windows-atacante` | 192.168.197.130 | Atacante | Não* |
| UbuntuLinux | `ubuntu-vitima` | 192.168.197.129 | Vítima | **Sim** |
| WazuhServer | `wazuh-server` | 192.168.197.128 | Manager + Indexer + Dashboard | n/a (servidor) |

\* Se você também instalou agente na WindowsVM, ajuste esta tabela.

Rede: as três VMs estão na mesma sub-rede `192.168.197.0/24` (indicar no print: NAT ou host-only do VMware/VirtualBox).

### Portas usadas

| Porta | Uso | Sentido |
|---|---|---|
| 1514/tcp | Envio de eventos do agente | Ubuntu → WazuhServer |
| 1515/tcp | Registro (enrollment) do agente | Ubuntu → WazuhServer |
| 443/tcp | Dashboard (HTTPS) | Navegador → WazuhServer |
| 55000/tcp | API do Wazuh | Interno |
| 22/tcp | SSH (administração e alvo do ataque, se for brute force) | → WazuhServer / UbuntuLinux |

> 📸 **COLOQUE O PRINT AQUI:** diagrama da topologia  
> Salvar como `05-evidencias/screenshots/01-ambiente/01-topologia.png` (pode ser feito no draw.io ou desenhado à mão e fotografado).

## Instalação

### 1. WazuhServer (all-in-one: manager + indexer + dashboard)

Acesso por SSH ao `192.168.197.128`:

```bash
ssh usuario@192.168.197.128
curl -sO https://packages.wazuh.com/4.x/wazuh-install.sh   # confira a versão atual na documentação oficial
sudo bash ./wazuh-install.sh -a
```

Ao final, o instalador exibe o usuário `admin` e a senha gerada. **Não commite a senha.**

Acesso ao dashboard: `https://192.168.197.128`

### 2. Agente na UbuntuLinux

No dashboard: **Agents → Deploy new agent**, escolher Linux/DEB, informar o IP do servidor (`192.168.197.128`) e copiar o comando gerado. Depois:

```bash
sudo systemctl daemon-reload
sudo systemctl enable wazuh-agent
sudo systemctl start wazuh-agent
sudo systemctl status wazuh-agent
```

### 3. Verificação

No WazuhServer: `sudo /var/ossec/bin/agent_control -l` deve listar o agente como **Active**.

## 📸 Prints necessários (salvar em `05-evidencias/screenshots/01-ambiente/`)

| Arquivo | O que deve aparecer | VM |
|---|---|---|
| `01-topologia.png` | Diagrama com as 3 VMs, IPs e papéis | — |
| `02-ips-das-vms.png` | Saída de `ip a` (Linux) e `ipconfig` (Windows) mostrando os 3 IPs | todas |
| `03-instalacao-wazuh-ok.png` | Fim da instalação com a mensagem de sucesso (**borre a senha**) | WazuhServer |
| `04-dashboard-login.png` | Tela de login do dashboard em `https://192.168.197.128` | navegador |
| `05-agente-active.png` | Dashboard → Agents com a UbuntuLinux como **Active** | navegador |
| `06-agent-control.png` | Saída de `agent_control -l` | WazuhServer |
