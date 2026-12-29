# 01 · Ambiente

Três VMs na mesma rede: a **WindowsVM** gera a atividade (e também tem agente), a **UbuntuLinux** é a vítima e o **WazuhServer** concentra manager, indexer e dashboard. Duas observações do meu lab: a WindowsVM é a máquina de onde parto os ataques, mas também roda um agente (os eventos dela são coletados e analisados); e todas as ações foram feitas por mim, em rede isolada.

## Topologia

| VM | Hostname / agente | IP | Papel | Agente Wazuh |
|---|---|---|---|---|
| WindowsVM | `Pedro-Windows` (agente) | 192.168.197.130 | Atacante | **Sim** |
| UbuntuLinux | `Pedro-Linux` (agente `UbuntuUser`) | 192.168.197.129 | Vítima | **Sim** |
| WazuhServer | `pedroPC` | 192.168.197.128 | Manager + Indexer + Dashboard | n/a (servidor) |

Rede: as três VMs ficam na mesma sub-rede `192.168.197.0/24` (VMware, rede NAT).

![Topologia do laboratório](../05-evidencias/screenshots/01-ambiente/01-topologia.png)

### Endereços IP confirmados

UbuntuLinux (`192.168.197.129`):

![IP da UbuntuLinux](../05-evidencias/screenshots/01-ambiente/02a-ip-ubuntu.png)

WindowsVM (`192.168.197.130`):

![IP da WindowsVM](../05-evidencias/screenshots/01-ambiente/02b-ip-windows.png)

WazuhServer (`192.168.197.128`, hostname `pedroPC`):

![IP do WazuhServer](../05-evidencias/screenshots/01-ambiente/02c-ip-wazuh-server.png)

## Instalação

### 1. WazuhServer (all-in-one: manager + indexer + dashboard)

```bash
ssh <usuario>@192.168.197.128
curl -sO https://packages.wazuh.com/4.x/wazuh-install.sh   # confira a versão atual na documentação
sudo bash ./wazuh-install.sh -a
```

Ao final, o instalador mostra o usuário `admin` e a senha gerada. **Não commite a senha.** Dashboard: `https://192.168.197.128`.

### 2. VMs de endpoint (Windows e Ubuntu)

| VM | SO | Recursos |
|---|---|---|
| UbuntuLinux | Ubuntu 26.04.1 LTS (kernel 7.0.0-48-generic), com **OpenSSH** instalado | 2 CPUs, 4 GB RAM, 50 GB disco, rede NAT |
| WindowsVM | Windows 10 Pro | 2 CPUs, 4 GB RAM, 60 GB disco, rede NAT |

### 3. Agente Wazuh no Windows

1. No dashboard: **Agents → Deploy new agent**.
2. Escolher **Windows (MSI)**, informar o servidor `192.168.197.128` e dar um nome ao agente.
3. Abrir o **PowerShell como administrador** na WindowsVM e colar o comando de download/instalação gerado.
4. Colar o comando do passo **Start the agent** (inicia o serviço Wazuh).

### 4. Agente Wazuh no Linux

1. No dashboard: **Deploy new agent → Linux → DEB amd64**, servidor `192.168.197.128`, nome do agente.
2. Conectar por SSH na UbuntuLinux: `ssh ubuntuuser@192.168.197.129`.
3. Colar o primeiro comando (instalação) e depois os comandos de iniciar o agente (`daemon-reload`, `enable`, `start`).

### 5. Verificação

- Dashboard → **Agents**: os dois agentes devem estar **Active** (pode levar de 30 s a 1 min e exigir atualizar a página).
- No servidor: `sudo /var/ossec/bin/agent_control -l`

Resultado: os dois agentes **Active**, nenhum desconectado.

![Agentes ativos](../05-evidencias/screenshots/01-ambiente/08-agentes-active.png)
