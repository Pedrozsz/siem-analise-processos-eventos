# 02 · Configuração

Ajustes que fiz para o Wazuh receber telemetria detalhada (Sysmon na WindowsVM), monitorar arquivos (FIM) e detectar o que o ataque produz (regras personalizadas).

| Item | Onde está |
|---|---|
| Sysmon na WindowsVM | seção 1 desta página |
| FIM (arquivos) | [`fim-syscheck.md`](fim-syscheck.md) |
| Regras `100200` e `100101` | [`regras-customizadas/`](regras-customizadas/) |

## Arquivos relevantes

| Arquivo | Onde | Função |
|---|---|---|
| `C:\Program Files (x86)\ossec-agent\ossec.conf` | WindowsVM | Configuração do agente Windows |
| `/var/ossec/etc/ossec.conf` | UbuntuLinux e WazuhServer | Configuração do agente / do manager |
| `/var/ossec/etc/rules/local_rules.xml` | WazuhServer | Regras customizadas |

Regra geral: **sempre que alterar um `ossec.conf` ou regra, reinicie o serviço** correspondente (agente ou manager).

## 1. Sysmon no Windows

O Sysmon registra criação de processos, conexões de rede, alterações de arquivo e outros eventos com muito mais detalhe que os logs padrão. Instalei apenas na **WindowsVM**.

1. Baixar o **Sysmon** em learn.microsoft.com (Sysinternals) e extrair.
2. Baixar um arquivo de configuração (por exemplo, o **sysmon-modular** de Olaf Hartong) e colocar `sysmonconfig.xml` na mesma pasta dos executáveis.
3. No PowerShell como administrador, na pasta do Sysmon:
   ```powershell
   .\Sysmon64.exe -i sysmonconfig.xml
   ```
4. Confirmar em `services.msc` que o serviço **Sysmon** está em execução.

### Enviar os logs do Sysmon ao Wazuh

Só instalar o Sysmon **não basta**: o agente precisa ser instruído a ler o canal do Sysmon. Editei (abrindo o Bloco de Notas **como administrador** e selecionando "Todos os arquivos") o `ossec.conf` do agente e adicionar, junto aos outros `<localfile>`:

```xml
<localfile>
  <location>Microsoft-Windows-Sysmon/Operational</location>
  <log_format>eventchannel</log_format>
</localfile>
```

> O nome do canal está no Event Viewer: *Applications and Services Logs → Microsoft → Windows → Sysmon → Operational → Properties → Full Name*.

Reiniciar o serviço **Wazuh** em `services.msc`.

**Como validar:** no dashboard, *Explore → Discover*, índice `wazuh-alerts-*` (ou `wazuh-archives-*`), busque:

```
data.win.system.providerName:"Microsoft-Windows-Sysmon" and data.win.system.eventID:1
```

O evento 1 é *Process Create*. Antes de adicionar o `<localfile>`, a busca por "sysmon" só retornava o evento do serviço, e não os eventos gerados pelo Sysmon.

**Resultado no lab:** eventos do agente `Pedro-Windows` com o processo (`data.win.eventdata.image`) e a linha de comando (`commandLine`), como `net user` e `net1 user`. Os `powershell secedit` que aparecem junto são verificações do próprio agente Wazuh (módulo SCA).

![Eventos do Sysmon no Discover](../05-evidencias/screenshots/02-configuracao/05-discover-sysmon-windows.png)

## 2. Sysmon for Linux (não executado)

Não instalei o Sysmon for Linux neste laboratório. A telemetria da UbuntuLinux vem do agente Wazuh lendo o journal do sistema (`journald`), o que já cobre o SSH (regras 5710, 5715, 5760). Instalar o Sysmon for Linux fica como evolução do projeto (ver "Limitações" no [relatório](../07-relatorio/relatorio.md)).

### Agente Linux: coleta do log do SSH

No Ubuntu recente o `/var/log/auth.log` fica vazio, porque o log do SSH fica só no journal. O `ossec.conf` do agente tem este bloco, e é ele que permite detectar o SSH:

```xml
<localfile>
  <log_format>journald</log_format>
  <location>journald</location>
</localfile>
```

Se o `wazuh-logcollector` não estiver rodando (`sudo /var/ossec/bin/wazuh-control status`), nenhuma linha do SSH chega ao Wazuh. Já me aconteceu: ver a lição no [relatório](../07-relatorio/relatorio.md).

## 3. Monitoramento de integridade de arquivos (FIM)

Detalhes e comandos em [`fim-syscheck.md`](fim-syscheck.md): pasta `C:\CompanyData` monitorada em tempo real no Windows na WindowsVM.

## 4. Regras customizadas

Arquivo: [`regras-customizadas/local_rules.xml`](regras-customizadas/local_rules.xml). Criei duas regras próprias: **`100200`** (nível 12), conta **Guest** do Windows habilitada (evento 4722); e **`100101`** (nível 10), **3 falhas de login SSH em 120 s** do mesmo IP, que aciona o Active Response. Explicação, depuração e teste em [`regras-customizadas/README.md`](regras-customizadas/README.md).

Regras carregadas no dashboard (*Server management → Rules*):

![Regras customizadas no dashboard](../05-evidencias/screenshots/02-configuracao/12-regras-customizadas-dashboard.png)
