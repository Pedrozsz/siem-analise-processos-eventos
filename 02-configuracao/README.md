# 02 · Configuração

Ajustes para o Wazuh receber telemetria detalhada (Sysmon) das duas VMs e, depois, detectar o que o ataque produz.

| Subpasta | Guarde aqui |
|---|---|
| `agentes/` | Cópia do `ossec.conf` de cada agente (Windows e Ubuntu), sem dados sensíveis |
| `regras-customizadas/` | Regras próprias (`local_rules.xml`) |
| `decoders/` | Decoders próprios (`local_decoder.xml`), se houver |

## Arquivos relevantes

| Arquivo | Onde | Função |
|---|---|---|
| `C:\Program Files (x86)\ossec-agent\ossec.conf` | WindowsVM | Configuração do agente Windows |
| `/var/ossec/etc/ossec.conf` | UbuntuLinux e WazuhServer | Configuração do agente / do manager |
| `/var/ossec/etc/rules/local_rules.xml` | WazuhServer | Regras customizadas |
| `/var/ossec/etc/decoders/local_decoder.xml` | WazuhServer | Decoders customizados |

Regra geral: **sempre que alterar um `ossec.conf` ou regra, reinicie o serviço** correspondente (agente ou manager).

## 1. Sysmon no Windows

Sysmon registra criação de processos, conexões de rede, alterações de arquivo e outros eventos com muito mais detalhe que os logs padrão.

1. Baixar o **Sysmon** em learn.microsoft.com (Sysinternals) e extrair.
2. Baixar uma configuração, por exemplo a do **Olaf Hartong** (sysmon-modular), e colocar `sysmonconfig.xml` na mesma pasta dos executáveis.
3. No PowerShell como administrador, na pasta do Sysmon:
   ```powershell
   .\Sysmon64.exe -i sysmonconfig.xml
   ```
4. Confirmar em `services.msc` que o serviço **Sysmon** está em execução.

### Enviar os logs do Sysmon ao Wazuh

Só instalar o Sysmon **não basta**: o agente precisa ser instruído a ler o canal do Sysmon. Editar (como administrador, abrindo o Bloco de Notas e selecionando "Todos os arquivos") o `ossec.conf` do agente e adicionar, junto aos outros `<localfile>`:

```xml
<localfile>
  <location>Microsoft-Windows-Sysmon/Operational</location>
  <log_format>eventchannel</log_format>
</localfile>
```

> O nome do canal está no Event Viewer: *Applications and Services Logs → Microsoft → Windows → Sysmon → Operational → Properties → Full Name*.

Reiniciar o serviço **Wazuh** em `services.msc`.

**Como validar:** no dashboard, *Explore → Discover*, selecione o índice de arquivamento (`archives`), filtre `agent.name` pela WindowsVM e confira que há eventos cujo canal é `Microsoft-Windows-Sysmon/Operational`.

> Observação do vídeo 1: antes dessa alteração, buscar "sysmon" retornava só o evento do serviço, não eventos gerados pelo Sysmon.

## 2. Sysmon for Linux (UbuntuLinux)

1. Seguir as instruções de instalação para Ubuntu do repositório **Sysinternals/SysmonForLinux** (adicionar o repositório da Microsoft).
2. `sudo apt-get update` e `sudo apt-get install sysmonforlinux`.
3. Baixar a configuração `collect-all` do repositório **microsoft/MSTIC-Sysmon** (coleta todos os eventos) e instalar:
   ```bash
   wget https://raw.githubusercontent.com/microsoft/MSTIC-Sysmon/refs/heads/main/linux/configs/collect-all.xml
   ls -la collect-all.xml
   sudo sysmon -i collect-all.xml
   ```
4. Os eventos ficam em `/var/log/syslog`. Teste: `tail /var/log/syslog` deve mostrar linhas com `sysmon` e `EventID 11`.

O agente Linux lê o syslog; confirme no `ossec.conf` (e anote aqui) que `/var/log/syslog` está monitorado.

**Como validar:** gere um evento (`whoami`) e, em *Discover*, filtre `agent.name` pela UbuntuLinux e busque `whoami`: o evento deve mostrar o processo executado.

## 3. Monitoramento de integridade de arquivos (FIM)

Detalhes e comandos em [`fim-syscheck.md`](fim-syscheck.md): pasta `company-data` monitorada em tempo real no Windows e no Linux.

## 4. Regras customizadas

Arquivo: [`regras-customizadas/local_rules.xml`](regras-customizadas/local_rules.xml). Duas regras próprias: **`100200`** (nível 12), conta **Guest** do Windows habilitada (evento 4722); e **`100101`** (nível 10), **3 falhas de login SSH em 120 s** do mesmo IP, que aciona o Active Response. Explicação, depuração e teste em [`regras-customizadas/README.md`](regras-customizadas/README.md).

## 📸 Prints necessários (salvar em `05-evidencias/screenshots/02-configuracao/`)

| Arquivo | O que deve aparecer | VM |
|---|---|---|
| `01-sysmon-windows-instalado.png` | PowerShell com a instalação do Sysmon concluída | WindowsVM |
| `02-sysmon-servico.png` | `services.msc` com o serviço Sysmon em execução | WindowsVM |
| `03-ossec-conf-windows.png` | `ossec.conf` com o novo `<localfile>` do Sysmon | WindowsVM |
| `04-restart-agente-windows.png` | Reinício do serviço Wazuh | WindowsVM |
| `05-discover-sysmon-windows.png` | *Discover* com eventos do canal `Microsoft-Windows-Sysmon/Operational` | navegador |
| `06-sysmon-linux-instalado.png` | Instalação do Sysmon for Linux e `sysmon -i` concluído | UbuntuLinux |
| `07-syslog-sysmon.png` | `tail /var/log/syslog` com eventos do Sysmon | UbuntuLinux |
| `08-discover-sysmon-linux.png` | *Discover* com o evento do `whoami` da UbuntuLinux | navegador |
| `09-regras-customizadas.png` | Conteúdo do `local_rules.xml` | WazuhServer |
| `10-fim-config-windows.png` | `<syscheck>` do `ossec.conf` do Windows com a nova pasta | WindowsVM |
| `11-fim-config-linux.png` | `<syscheck>` do `ossec.conf` do Linux com `/opt/company-data` | UbuntuLinux |
| `12-regra-100200-dashboard.png` | *Custom rules → local_rules.xml* com a regra `100200` | navegador |
| `13-regra-100101-dashboard.png` | O mesmo arquivo com a regra `100101` | navegador |
