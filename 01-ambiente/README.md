# 01 · Ambiente

## Topologia

| VM | Hostname / agente | IP | Papel | Agente Wazuh |
|---|---|---|---|---|
| WindowsVM | `Pedro-Windows` (agente) | 192.168.197.130 | Atacante | **Sim** |
| UbuntuLinux | `Pedro-Linux` | 192.168.197.129 | Vítima | **Sim** |
| WazuhServer | `wazuh-server` | 192.168.197.128 | Manager + Indexer + Dashboard | n/a (servidor) |

Rede: as três VMs estão na mesma sub-rede `192.168.197.0/24`

```
 [WindowsVM] ── ataque ──► [UbuntuLinux]
   .130  │                    .129  │
   agente│                    agente│
         └──── eventos (1514) ──────┴──────► [WazuhServer .128]
```

### Endereços IP confirmados

UbuntuLinux (`192.168.197.129`):

![IP da UbuntuLinux](../05-evidencias/screenshots/01-ambiente/02a-ip-ubuntu.png)

WindowsVM (`192.168.197.130`):

![IP da WindowsVM](../05-evidencias/screenshots/01-ambiente/02b-ip-windows.png)

### Portas usadas

| Porta | Uso | Sentido |
|---|---|---|
| 1514/tcp | Envio de eventos do agente | Windows e Ubuntu → WazuhServer |
| 1515/tcp | Registro (enrollment) do agente | Windows e Ubuntu → WazuhServer |
| 443/tcp | Dashboard (HTTPS) | Navegador → WazuhServer |
| 55000/tcp | API do Wazuh | Interno |
| 22/tcp | SSH (administração e alvo da força bruta) | → UbuntuLinux / WazuhServer |

> Se o servidor não receber eventos de uma VM, verifique se algo bloqueia o acesso dela à porta **1514** do IP do servidor.

> 📸 **COLOQUE O PRINT AQUI:** diagrama da topologia → `05-evidencias/screenshots/01-ambiente/01-topologia.png`

## Instalação

### 1. WazuhServer (all-in-one: manager + indexer + dashboard)

```bash
ssh usuario@192.168.197.128
curl -sO https://packages.wazuh.com/4.x/wazuh-install.sh   # confira a versão atual na documentação
sudo bash ./wazuh-install.sh -a
```

Ao final, o instalador mostra o usuário `admin` e a senha gerada. **Não commite a senha.** Dashboard: `https://192.168.197.128`.

### 2. VMs de endpoint

| VM | SO | Recursos (referência do vídeo 1) |
|---|---|---|
| UbuntuLinux | Ubuntu Server 24.04, com **OpenSSH** instalado | 2 CPUs, 4 GB RAM, 50 GB disco, rede NAT |
| WindowsVM | Windows 10 Pro | 2 CPUs, 4 GB RAM, 60 GB disco, rede NAT |

Opcional no Windows: habilitar a Área de Trabalho Remota (RDP) para trabalhar na VM de forma mais confortável que pelo console do VMware.

### 3. Agente Wazuh no Windows

1. No dashboard: **Agents → Deploy new agent**.
2. Escolher **Windows (MSI)**, informar o servidor `192.168.197.128` e dar um nome ao agente.
3. Abrir o **PowerShell como administrador** na WindowsVM e colar o comando de download/instalação gerado.
4. Colar o comando do passo **Start the agent** (inicia o serviço Wazuh).

### 4. Agente Wazuh no Linux

1. No dashboard: **Deploy new agent → Linux → DEB amd64**, servidor `192.168.197.128`, nome do agente.
2. Conectar por SSH na UbuntuLinux: `ssh usuario@192.168.197.129`.
3. Colar o primeiro comando (instalação) e depois os comandos de iniciar o agente (`daemon-reload`, `enable`, `start`).

### 5. Verificação

- Dashboard → **Agents**: os dois agentes devem estar **Active** (pode levar de 30 s a 1 min e exigir atualizar a página).
- No servidor: `sudo /var/ossec/bin/agent_control -l`

Resultado: os dois agentes **Active**, nenhum desconectado.

![Agentes ativos](../05-evidencias/screenshots/01-ambiente/08-agentes-active.png)

| Arquivo | O que deve aparecer | VM |
|---|---|---|
| `01-topologia.png` | Diagrama com as 3 VMs, IPs e papéis | — |
| `02c-ip-wazuh-server.png` | `ip a` no WazuhServer mostrando `192.168.197.128` | WazuhServer |
| `03-instalacao-wazuh-ok.png` | Fim da instalação com sucesso (**borre a senha**) | WazuhServer |
| `04-dashboard-login.png` | Login em `https://192.168.197.128` | navegador |
| `05-deploy-agent-windows.png` | Tela *Deploy new agent* preenchida para Windows | navegador |
| `06-instalacao-agente-windows.png` | PowerShell (admin) com a instalação e o serviço iniciado | WindowsVM |
| `07-instalacao-agente-linux.png` | Terminal SSH com a instalação do agente DEB | UbuntuLinux |
| `09-agent-control.png` | Saída de `agent_control -l` | WazuhServer |
